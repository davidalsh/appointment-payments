'use client';

import { useState } from 'react';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Appointment } from '@/types/appointment';
import { createCheckoutSession } from '@/lib/api';
import { formatDateTime, formatPrice } from '@/lib/utils';
import { Calendar, User, Mail, DollarSign, CreditCard, Loader2 } from 'lucide-react';

interface AppointmentCardProps {
  appointment: Appointment;
}

export function AppointmentCard({ appointment }: AppointmentCardProps) {
  const [paying, setPaying] = useState(false);

  const handlePayment = async () => {
    try {
      setPaying(true);
      
      const checkoutData = {
        success_url: `${window.location.origin}/payment/success?appointment_id=${appointment.id}`,
        cancel_url: `${window.location.origin}/payment/cancel?appointment_id=${appointment.id}`,
      };

      const response = await createCheckoutSession(appointment.id, checkoutData);
      
      // Redirect to Stripe Checkout
      window.location.href = response.checkout_url;
    } catch (error) {
      console.error('Payment error:', error);
      // TODO: Show error toast/notification
    } finally {
      setPaying(false);
    }
  };

  return (
    <Card className="hover:shadow-lg transition-shadow">
      <CardHeader>
        <CardTitle className="flex items-center gap-2 text-lg">
          <User className="h-4 w-4 text-muted-foreground" />
          {appointment.provider_name}
        </CardTitle>
        <CardDescription className="flex items-center gap-2">
          <Calendar className="h-3 w-3" />
          {formatDateTime(appointment.appointment_time)}
        </CardDescription>
      </CardHeader>
      <CardContent className="space-y-4">
        <div className="space-y-2">
          <div className="flex items-center gap-2 text-sm text-muted-foreground">
            <Mail className="h-3 w-3" />
            {appointment.client_email}
          </div>
          <div className="flex items-center gap-2 font-semibold text-lg">
            {formatPrice(appointment.price)}
          </div>
        </div>
        <Button 
          onClick={handlePayment} 
          disabled={paying}
          className="w-full"
          size="sm"
        >
          {paying ? (
            <>
              <Loader2 className="mr-2 h-4 w-4 animate-spin" />
              Processing...
            </>
          ) : (
            <>
              <CreditCard className="mr-2 h-4 w-4" />
              Pay {formatPrice(appointment.price)}
            </>
          )}
        </Button>
      </CardContent>
    </Card>
  );
}