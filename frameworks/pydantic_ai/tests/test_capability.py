import httpx
import pytest
from pydantic_ai import Agent
from pydantic_ai.exceptions import UnexpectedModelBehavior
from pydantic_ai.messages import ModelResponse, TextPart, ToolCallPart, ToolReturnPart
from pydantic_ai.models.function import AgentInfo, FunctionModel

from pydantic_ai_skip_the_rest import SoftwareCosts


def asks(tool, args, seen):
    """A model that calls one tool and then repeats what it got."""

    def model(messages, info: AgentInfo):
        seen['tools'] = sorted(t.name for t in info.function_tools)
        seen['instructions'] = info.instructions
        seen['messages'] = messages
        back = [p for m in messages for p in m.parts if isinstance(p, ToolReturnPart)]
        return ModelResponse(parts=[TextPart(str(back[-1].content))] if back else [ToolCallPart(tool, args)])

    return FunctionModel(model)


@pytest.fixture
def api(monkeypatch):
    calls = []

    def answer(request):
        calls.append(request.url)
        if 'nothing-like-it' in str(request.url):
            return httpx.Response(404, json={'error': 'no such tool', 'close': ['Calendly']})
        return httpx.Response(200, json={'name': 'Calendly', 'says': '$144 a month'})

    real = httpx.AsyncClient
    monkeypatch.setattr('pydantic_ai_skip_the_rest.httpx.AsyncClient', lambda **k: real(transport=httpx.MockTransport(answer), **k))
    return calls


def test_one_question(api):
    seen = {}
    out = Agent(asks('software_cost', {'tool': 'calendly', 'people': 12}, seen), capabilities=[SoftwareCosts()]).run_sync('?').output
    assert '$144' in out and dict(api[0].params) == {'tool': 'calendly', 'people': '12'} and api[0].path == '/api/cost'
    assert seen['tools'] == ['compare_software', 'find_software', 'software_cost'] and "maker's page" in seen['instructions']


def test_the_size_of_the_team(api):
    seen = {}
    Agent(asks('compare_software', {'tools': ['calendly', 'acuity']}, seen), capabilities=[SoftwareCosts(people=7)]).run_sync('?')
    assert dict(api[0].params) == {'tools': 'calendly,acuity', 'people': '7'} and '7 people' in seen['instructions']


def test_a_no_goes_back_to_the_model(api):
    seen = {}
    try:
        Agent(asks('software_cost', {'tool': 'nothing-like-it', 'people': 2}, seen), capabilities=[SoftwareCosts()]).run_sync('?')
    except UnexpectedModelBehavior:
        pass  # this model asks the same again, so some versions give up
    assert 'Calendly' in str(seen['messages'])


def test_from_a_spec():
    Agent.from_spec({'model': 'test', 'capabilities': [{'SoftwareCosts': {'people': 5}}]}, custom_capability_types=[SoftwareCosts])


@pytest.mark.live
@pytest.mark.parametrize(
    'tool,args', [('software_cost', {'tool': 'calendly', 'people': 12}), ('find_software', {'words': 'invoicing', 'people': 4}), ('compare_software', {'tools': ['acuity-scheduling', 'booksy'], 'people': 6})]
)
def test_the_real_server(tool, args):
    out = Agent(asks(tool, args, {}), capabilities=[SoftwareCosts()]).run_sync('?').output
    assert 'error' not in out[:40] and 'http' in out and len(out) > 200, out[:300]
