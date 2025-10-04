export interface Appointment {
  id: string;
  provider_name: string;
  appointment_time: string;
  client_email: string;
  price: string;
  created_at: string;
  updated_at: string;
}

export interface CreateAppointmentData {
  provider_name: string;
  appointment_time: string;
  client_email: string;
  price: string;
}

export interface CheckoutRequest {
  success_url: string;
  cancel_url: string;
}

export interface CheckoutResponse {
  session_id: string;
  checkout_url: string;
  status: string;
  appointment_id: string;
}

