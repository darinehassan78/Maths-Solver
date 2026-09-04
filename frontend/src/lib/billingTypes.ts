export interface CheckoutSessionOut {
  checkout_url: string;
}

export interface PortalSessionOut {
  portal_url: string;
}

export interface SubscriptionStatusOut {
  subscription_status: string;
  has_active_subscription: boolean;
  current_period_end: string | null;
}
