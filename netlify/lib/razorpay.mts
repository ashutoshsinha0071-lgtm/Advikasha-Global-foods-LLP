// Shared helpers for the Razorpay functions. No dependencies on purpose: the
// site publishes the repository root, so an npm install would also publish
// node_modules.
import { createHmac, timingSafeEqual } from "node:crypto";

declare const Netlify: { env: { get(name: string): string | undefined } };

export type Keys = { id: string; secret: string };

/**
 * Keys for this deploy, or null when online payment is not available.
 * Test keys are ignored on the live site, so a real buyer can never "pay"
 * with Razorpay's test mode. They work on deploy previews and locally.
 */
export function getKeys(deployContext?: string): Keys | null {
  const id = Netlify.env.get("RAZORPAY_KEY_ID")?.trim();
  const secret = Netlify.env.get("RAZORPAY_KEY_SECRET")?.trim();
  if (!id || !secret) return null;
  if (deployContext === "production" && !id.startsWith("rzp_live_")) return null;
  return { id, secret };
}

export function signatureMatches(orderId: string, paymentId: string, signature: string, secret: string): boolean {
  const expected = createHmac("sha256", secret).update(`${orderId}|${paymentId}`).digest();
  if (!/^[0-9a-f]{64}$/i.test(signature)) return false;
  return timingSafeEqual(expected, Buffer.from(signature, "hex"));
}

export function json(status: number, body: unknown): Response {
  return Response.json(body, { status, headers: { "cache-control": "no-store" } });
}

export async function readBody(req: Request): Promise<Record<string, unknown> | null> {
  try {
    const body = await req.json();
    return body && typeof body === "object" && !Array.isArray(body) ? body : null;
  } catch {
    return null;
  }
}
