// POST /api/verify-payment: confirms that a payment result really came from
// Razorpay, by checking its HMAC-SHA256 signature with the key secret.
import type { Config, Context } from "@netlify/functions";
import { getKeys, json, readBody, signatureMatches } from "../lib/razorpay.mts";

export default async (req: Request, context: Context) => {
  const keys = getKeys(context.deploy?.context);
  if (!keys) return json(503, { verified: false, error: "payments_unavailable" });

  const body = await readBody(req);
  const orderId = body?.razorpay_order_id;
  const paymentId = body?.razorpay_payment_id;
  const signature = body?.razorpay_signature;
  if (
    typeof orderId !== "string" || !orderId ||
    typeof paymentId !== "string" || !paymentId ||
    typeof signature !== "string" || !signature
  ) return json(400, { verified: false, error: "missing_fields" });

  if (!signatureMatches(orderId, paymentId, signature, keys.secret)) {
    console.warn("Razorpay signature mismatch", orderId.slice(0, 40), paymentId.slice(0, 40));
    return json(400, { verified: false, error: "signature_mismatch" });
  }
  return json(200, { verified: true, order_id: orderId, payment_id: paymentId });
};

export const config: Config = {
  path: "/api/verify-payment",
  method: "POST",
  rateLimit: { windowLimit: 30, windowSize: 60, aggregateBy: ["ip", "domain"] },
};
