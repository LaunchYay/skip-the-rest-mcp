# What online software costs a small team: 184 tools at 1, 5, 10, 25 and 50 people, prices read in December 2026

One dated snapshot of published prices, worked out for five team sizes. Every sum names the maker's page it rests on and the day that page was last seen, between 24 and 29 December 2026. It won't be updated. The prices of today: https://skiptherest.com/guides/free-plans

## The file

team-costs-2026-12.csv, 920 rows: 184 tools times five team sizes. UTF-8, comma separated.

| Column | What it holds |
|---|---|
| tool | name of the tool. Odoo stands here twice, once as a CRM and once for invoicing |
| maker_site | the maker's own site |
| people | team size: 1, 5, 10, 25 or 50 |
| answer | sum, at most, free, by use, on request, not known or not sold (see below) |
| cost_a_month | the cheapest plan that covers that many people, for a month. Empty where there is no sum |
| currency | USD or EUR. Nothing was converted |
| plan | the plan that gives this sum |
| source_page | the maker's page |
| source_seen_on | the day that page was last seen |

## Ask it without a network

`cost.py` answers from this file and calls nothing. It needs Python 3 and no packages.

```sh
python3 cost.py Calendly 10
```

Leave the number out for every team size in the file. `python3 cost.py --tools` gives the names.

## The words in the column answer

- **sum**: the cost in the row is the cheapest that was found.
- **at most**: the cost in the row is right, but a cheaper plan of the same maker may do as well, and what that comes to couldn't be found.
- **free**: a plan that costs nothing covers that many people. A trial doesn't count.
- **by use**: nothing for each person, but a price for each thing you do.
- **on request**: the maker gives the price only when asked.
- **not known**: no price was found on the maker's pages. That doesn't mean that there is none.
- **not sold**: no plan of this maker holds a team of that size.

115 of the 184 have a free plan for one person.

## Sums that need a word of explanation

- Cheapest means paid by the month. Where only a price for a year at once was found, the row holds a twelfth of that. This is so in at least one row of: Front, GetAccept, Hootsuite, Memtime, Pabbly Connect, Scrive, SurveyMonkey.
- By the month, but bound for a year, in at least one row of: Adobe Acrobat, GetAccept.
- A price for each answer by AI comes on top at: Front, Help Scout, Hiver, Intercom, Re:amaze.
- by use: eSignatures.com, which asks a price for each contract.
- The price is the one in euros at: Kimai, Memtime, Moneybird, Scrive, solidtime. No price in dollars was used there.
- at most, in at least one row of: ActiveCampaign, Adobe Acrobat, Documenso, DocuSeal, Fireflies.ai, GetResponse, Pabbly Connect, Signaturely, Typeform.

## How it was made

Software of Skip The Rest reads the makers' own public pages, keeps each price with its page and day, and works out the cheapest plan that covers the number of people. The rows were read from its public interface on 29 December 2026. That day 20 sums, picked at random, were opened again on the makers' pages, and all 20 were right. Nobody tested the tools themselves. The method: https://skiptherest.com/how-we-check. The interface, for another number of people: https://skiptherest.com/api

## What it can't tell you

- The tools were picked because small teams look for them. It is no random sample of all software.
- The sum covers people only. Extra use, add-ons, taxes and discounts are left out.
- A plan that covers the people may lack a feature that you need.
- Some makers show other prices in other countries.
- Prices change. Look at the maker's page before you rely on a sum.

## Licence

CC BY 4.0, for this file. Use it for what you like and name Skip The Rest as the source, with a link to https://skiptherest.com.

## Who made it

Skip The Rest, a software directory (https://skiptherest.com). Makers can pay it for a verified page; that has no part in these figures. Corrections: hello@skiptherest.com
