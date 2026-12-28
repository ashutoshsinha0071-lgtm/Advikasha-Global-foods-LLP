// POST /api/create-order: creates a Razorpay order for a sample-pack order.
// The amount is worked out here from the number of packs. A price sent by the
// browser is never used.
import type { Config, Context } from "@netlify/functions";
import { getKeys, json, readBody } from "../lib/razorpay.mts";

// Keep in step with PRICE in buy-samples.html. Rupees per 25 g pack, incl. GST.
const PRICE_INR: Record<string, number> = { India: 650, Export: 6750 };
const MIN_PAISE = 100;
const MAX_PACKS = 100;

export default async (req: Request, context: Context) => {
  const keys = getKeys(context.deploy?.context);
  if (!keys) return json(503, { error: "payments_unavailable" });

  const body = await readBody(req);
  const delivery = body?.delivery;
  const products = body?.products;
  const ref = body?.ref;
  if (typeof delivery !== "string" || !Object.hasOwn(PRICE_INR, delivery)) return json(400, { error: "invalid_delivery" });
  if (typeof ref !== "string" || !/^ADV-S-\d{6}-[A-Z0-9]{1,6}$/.test(ref)) return json(400, { error: "invalid_reference" });
  if (
    !Array.isArray(products) || !products.length || products.length > MAX_PACKS ||
    !products.every((p) => typeof p === "string" && p.trim() && p.length <= 120) ||
    new Set(products).size !== products.length
  ) return json(400, { error: "invalid_products" });

  const amount = products.length * PRICE_INR[delivery] * 100;
  if (amount < MIN_PAISE) return json(400, { error: "invalid_amount" });

  // Short item codes ("1, 44, D2"), because Razorpay notes hold 256 characters.
  const items = products.map((p) => /^(?:Item (\d+)|Stuffed dates (D\d+))/.exec(p)?.slice(1).find(Boolean) ?? p.slice(0, 20)).join(", ");

  let res: Response;
  let order: { id?: string; amount?: number; currency?: string; error?: { code?: string; description?: string } };
  try {
    res = await fetch("https://api.razorpay.com/v1/orders", {
      method: "POST",
      headers: {
        "content-type": "application/json",
        authorization: `Basic ${Buffer.from(`${keys.id}:${keys.secret}`).toString("base64")}`,
      },
      body: JSON.stringify({
        amount,
        currency: "INR",
        receipt: ref,
        notes: { order_ref: ref, delivery, packs: String(products.length), items: items.slice(0, 250) },
      }),
      signal: AbortSignal.timeout(15000),
    });
    order = await res.json();
  } catch (e) {
    console.error("Razorpay order request failed", ref, e instanceof Error ? e.message : e);
    return json(500, { error: "order_failed" });
  }
  if (!res.ok || !order.id) {
    console.error("Razorpay refused the order", ref, res.status, order.error?.code, order.error?.description);
    return res.status === 401 ? json(401, { error: "razorpay_auth_failed" }) : json(500, { error: "order_failed" });
  }
  return json(200, { order_id: order.id, amount: order.amount, currency: order.currency, key_id: keys.id });
};

export const config: Config = {
  path: "/api/create-order",
  method: "POST",
  rateLimit: { windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] },
};
