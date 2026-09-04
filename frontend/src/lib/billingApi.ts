import { request } from "./api";
import type { CheckoutSessionOut, PortalSessionOut, SubscriptionStatusOut } from "./billingTypes";

export function fetchSubscriptionStatus(): Promise<SubscriptionStatusOut> {
  return request<SubscriptionStatusOut>("/api/billing/status");
}

export function startCheckout(): Promise<CheckoutSessionOut> {
  return request<CheckoutSessionOut>("/api/billing/checkout", { method: "POST" });
}

export function fetchPortalUrl(): Promise<PortalSessionOut> {
  return request<PortalSessionOut>("/api/billing/portal");
}
