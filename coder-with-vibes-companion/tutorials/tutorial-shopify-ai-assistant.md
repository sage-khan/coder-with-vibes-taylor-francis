# Tutorial: Build a Shopify AI Assistant

A small merchant's actual support load is mostly the same three questions on repeat: where's my order, do you have this in stock, and what's the return policy. None of that needs a human's judgment, and all of it needs an actual, correct answer pulled from real store data, not a chatbot that sounds confident and gets the order status wrong.

## Requirements

The realistic client is a single-store Shopify merchant, small enough that a dedicated support team isn't in the budget yet. Concrete capabilities:

- Given an order number or the email it was placed under, answer "where's my order" with the real, current fulfillment status.
- Answer product and stock questions from the real catalog, not a stale export.
- Flag, for the merchant's own review, products trending toward stockout based on recent order velocity against current inventory, not a formal demand forecast, just an honest early warning.

Done means: a customer or the merchant asks a real question and gets an answer that matches what the Shopify admin panel itself would show, right now, not a cached or guessed version of it.

## Stack

**The Shopify Admin GraphQL API**, not the REST Admin API. Shopify's own current developer documentation steers new app development toward GraphQL, it's the actively maintained surface for new capabilities, where the REST Admin API is treated as the legacy path. Building a new integration on the path Shopify itself is de-emphasizing is worth avoiding for anything meant to keep working past this year.

**A custom app with an Admin API access token**, scoped to exactly the resources this needs (`read_orders`, `read_products`, `read_inventory`), rather than a public app built for the OAuth flow and App Store distribution. A custom app is the right tool for a single merchant's own store; the OAuth consent flow and App Store review process exist to support installing your app across many different merchants' stores, real overhead this specific job doesn't need.

**Direct API lookups, not a vector index.** This is a deliberately different architecture from the document-search tutorials in this same directory, on purpose: a customer asking about order 1042 already has the identifier that finds it exactly, and a product name search is a structured catalog lookup, not a semantic one. Reaching for embeddings here would be solving a problem this data doesn't actually have.

## Architecture

Two direct-lookup functions do almost all the real work: one takes an order number or customer email and pulls the order's current status straight from the API, the other takes a product name or SKU and pulls current stock straight from inventory. Nothing here gets pre-indexed or cached longer than a request, because stale order status is a worse failure than a slightly slower live lookup. The stockout-velocity flag is the one piece that runs on a schedule rather than per-question: a daily job compares each product's units sold in the last 7 days against its current inventory level and flags anything crossing a simple, explicit threshold, not a machine-learning forecast dressed up as one.

## Stage 1: custom app and a first real lookup

```
Persona: You are a Python developer building a Shopify integration.

Context: I've created a custom app in the Shopify admin with
read_orders, read_products, and read_inventory scopes, and generated
an Admin API access token.

Instruction: Write a smoke-test script that queries the GraphQL Admin API for
the 10 most recent orders (id, name, fulfillmentStatus) and prints
them.

Format: main.py, requirements.txt, a .env.example (never the token
itself).
```

## Stage 2: order lookup by number or email

```
Persona: You are a Python developer building a direct order-status
lookup.

Context: Basic API access works. Here's that code: [paste it]. I need
to look up a specific order's real-time status by order number or by
the customer's email (which may match multiple orders).

Instruction: Write a get_order_status(identifier) function using the GraphQL
Admin API that returns fulfillment status, tracking info if available,
and the order date. If the identifier is an email matching multiple
orders, return the most recent one by default and note that others
exist.

Format: Extend the project with orders.py.
```

## Stage 3: product and stock Q&A

```
Persona: You are a Python developer building a catalog lookup.

Context: Order lookup works. I need the same directness for product
and inventory questions.

Instruction: Write a get_product_info(query) function that searches products
by title or SKU via the GraphQL Admin API and returns current price
and inventory quantity across all locations, and wire both this and
the order lookup into a single ask() function that routes a
plain-English question to the right lookup based on whether it
mentions an order or a product.

Format: Extend the project with products.py and assistant.py, plus a
CLI loop.
```

## Stage 4: the stockout-velocity flag

```
Persona: You are a Python developer building a scheduled inventory
report, and being honest about what it actually is, an early warning,
not a forecast.

Context: I want a daily job that compares each product's units sold in
the last 7 days against current inventory and flags anything where
current stock would run out in fewer than a defined number of days at
the current sale rate.

Instruction: Write a stockout_flag() function that pulls the last 7 days of
order line items, computes a simple daily sell-through rate per
product, divides current inventory by that rate, and flags anything
under a configurable day threshold. State plainly in the output that
this is a simple velocity projection, not a demand forecast, and that
a slow week can make it wrong in both directions.

Format: Extend the project with a scheduled report.py, runnable via
cron, output to wherever the merchant actually checks it.
```

## What verified actually looks like

Look up a real order by number and confirm the status matches what the Shopify admin panel shows for it right now. Look up the same order by the email on the account and confirm the identity resolution behaves correctly when multiple orders share that email. Manually drop a test product's inventory low and confirm the stockout flag actually catches it. Read the stockout flag's own caveat language out loud and make sure it doesn't quietly start sounding more certain than the underlying math actually is.
