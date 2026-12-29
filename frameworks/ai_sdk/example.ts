import { generateText, isStepCount } from 'ai';
import { softwareTools } from 'skip-the-rest-ai-sdk';

const { text } = await generateText({
  model: 'openai/gpt-5-mini',
  prompt: 'What does Acuity Scheduling cost for 20 people, and where does that stand?',
  tools: softwareTools,
  stopWhen: isStepCount(3),
});

console.log(text);
