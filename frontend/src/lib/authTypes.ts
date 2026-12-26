export interface User {
  id: string;
  email: string;
  has_gemini_api_key: boolean;
  subscription_status: string;
  has_active_subscription: boolean;
  is_admin?: boolean; // can see private material (backend ADMIN_EMAILS)
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
}
