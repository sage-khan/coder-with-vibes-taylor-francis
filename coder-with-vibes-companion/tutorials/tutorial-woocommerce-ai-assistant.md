# Tutorial: Build a WooCommerce AI Assistant

Same problem as the Shopify tutorial in this same directory, order status and stock questions eating a small merchant's time, but a genuinely different platform underneath it: WooCommerce runs on the merchant's own WordPress hosting, not a managed SaaS platform, which changes the very first thing this tutorial has to check before anything else.

## Requirements

The realistic client is a small merchant running WooCommerce on self-hosted WordPress, without a Shopify subscription and often without dedicated hosting support either. Concrete capabilities:

- Given an order number or the email it was placed under, answer "where's my order" with the real, current order status.
- Answer product and stock questions from the live catalog.
- Flag products trending toward stockout using the same honest, simple sell-through-velocity logic as the Shopify tutorial, not a demand forecast.

Done means: the same as the Shopify version, an answer that matches what the WooCommerce admin screen itself shows right now, not a stale or guessed one.

## Stack

**The WooCommerce REST API (v3)**, authenticated with a **Consumer Key and Consumer Secret over HTTPS using HTTP Basic Auth**, the Consumer Key as the username and the Consumer Secret as the password. WooCommerce's own REST API documentation is explicit that this is the straightforward path once the connection is over HTTPS, which any real production store should be. The alternative, OAuth 1.0a "one-legged" authentication, exists specifically to protect credentials on a plain, unencrypted HTTP connection, and shouldn't be the normal path for a store that's actually live.

**Direct API lookups, not a vector index**, for exactly the same reason as the Shopify tutorial: order numbers and product SKUs are already exact identifiers, and reaching for semantic search over structured catalog and order data would be solving a problem that doesn't exist here.

**A first, WooCommerce-specific check the Shopify tutorial doesn't need**: confirming the REST API is actually reachable at all. Because WooCommerce lives on the merchant's own hosting, security plugins (Wordfence and similar) and some hosting-provider firewalls block or rate-limit REST API traffic by default, a real, common failure mode a managed SaaS platform like Shopify simply doesn't have. This gets checked in Stage 1, before anything else, on purpose.

## Architecture

Identical shape to the Shopify tutorial, on purpose, since the underlying business problem is the same: two direct-lookup functions (order status, product and stock) do the real work, live against the API rather than a cache, plus a scheduled stockout-velocity job. The only real architectural difference is upstream of the code, confirming the API endpoint is actually open and unblocked before building against it.

## Stage 1: confirm the API is actually reachable

```
Persona: You are a Python developer building a WooCommerce integration
on a self-hosted WordPress store.

Context: I have a WooCommerce REST API Consumer Key and Consumer
Secret, generated from WooCommerce > Settings > Advanced > REST API in
the WordPress admin. Before writing real integration logic, I need to
confirm the API is actually reachable, since security plugins and some
hosting firewalls block REST API traffic on self-hosted WordPress by
default.

Instruction: Write a smoke-test script that calls GET /wp-json/wc/v3/orders
using Basic Auth (Consumer Key as username, Consumer Secret as
password) over HTTPS, and prints either the first few orders or a
clear, specific error if the request is blocked, times out, or returns
a non-JSON response (a strong sign a security plugin is intercepting
it before it reaches WooCommerce at all).

Format: main.py, requirements.txt, a .env.example (never the actual
keys).
```

If this fails with anything other than a clean 401, the fix is almost always in the hosting environment (a firewall rule, a security plugin's API-blocking setting), not in the Python code, confirm that before debugging the client further.

## Stage 2: order lookup by number or email

```
Persona: You are a Python developer building a direct order-status
lookup against the WooCommerce REST API.

Context: Basic Auth access is confirmed working. I need to look up a
specific order's real status by order number, or by the customer's
billing email.

Instruction: Write a get_order_status(identifier) function that calls
GET /wp-json/wc/v3/orders/{id} for a numeric identifier, or
GET /wp-json/wc/v3/orders?search={email} for an email, and returns
status, line items, and any tracking meta if present. If an email
matches multiple orders, return the most recent and note the others.

Format: Extend the project with orders.py.
```

## Stage 3: product and stock Q&A

```
Persona: You are a Python developer building a catalog lookup against
the WooCommerce REST API.

Context: Order lookup works. I need the same for product and
inventory questions.

Instruction: Write a get_product_info(query) function using
GET /wp-json/wc/v3/products?search={query} that returns current price
and stock_quantity, and wire it together with order lookup into a
single ask() function that routes a plain-English question to the
right one.

Format: Extend the project with products.py and assistant.py, plus a
CLI loop.
```

## Stage 4: the stockout-velocity flag

```
Persona: You are a Python developer building the same honest early-
warning report as the Shopify version of this tool.

Context: I want a daily job comparing each product's units sold in the
last 7 days (from the orders endpoint, filtered by date and status) to
its current stock_quantity, flagging anything projected to run out
inside a configurable day threshold.

Instruction: Write a stockout_flag() function using the orders and products
endpoints, computing a simple daily sell-through rate and flagging
accordingly. State plainly in the output that this is a velocity
projection, not a demand forecast.

Format: Extend the project with a scheduled report.py, runnable via
cron.
```

## What verified actually looks like

Confirm Stage 1's connectivity check actually passes cleanly on the target store before trusting anything built on top of it, this is the step most tutorials for hosted SaaS platforms skip and self-hosted WooCommerce genuinely needs. Look up a real order by number and by email and confirm both match the WooCommerce admin screen. Manually drop a test product's stock low and confirm the stockout flag catches it. If the merchant's host blocks the REST API entirely and can't be configured otherwise, that's a real, honest limitation worth telling the client about directly rather than working around it in a way that quietly weakens their site's security posture.
