import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { Button } from '@/components/ui/button';
import { Appointment } from '@/types/appointment';
import { AppointmentCard } from './appointment-card';
import { Calendar, RefreshCw } from 'lucide-react';

interface AppointmentListProps {
  appointments: Appointment[];
  loading: boolean;
  onRefresh: () => void;
}

export function AppointmentList({ appointments, loading, onRefresh }: AppointmentListProps) {
  if (loading) {
    return (
      <>
        <div className="flex items-center justify-between">
          <h2 className="text-2xl font-semibold tracking-tight">All Appointments</h2>
          <Button onClick={onRefresh} variant="outline" size="sm" disabled={loading}>
            <RefreshCw className="h-4 w-4 animate-spin" />
          </Button>
        </div>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {[...Array(6)].map((_, i) => (
            <Card key={i} className="animate-pulse">
              <CardHeader>
                <div className="h-4 bg-neutral-200 dark:bg-neutral-800 rounded w-3/4"></div>
                <div className="h-3 bg-neutral-200 dark:bg-neutral-800 rounded w-1/2 mt-2"></div>
              </CardHeader>
              <CardContent className="space-y-2">
                <div className="h-3 bg-neutral-200 dark:bg-neutral-800 rounded"></div>
                <div className="h-3 bg-neutral-200 dark:bg-neutral-800 rounded w-5/6"></div>
              </CardContent>
            </Card>
          ))}
        </div>
      </>
    );
  }

  if (appointments.length === 0) {
    return (
      <>
        <div className="flex items-center justify-between">
          <h2 className="text-2xl font-semibold tracking-tight">All Appointments</h2>
          <Button onClick={onRefresh} variant="outline" size="sm">
            <RefreshCw className="h-4 w-4" />
          </Button>
        </div>
        <Card>
          <CardContent className="pt-6 text-center text-muted-foreground">
            <Calendar className="h-12 w-12 mx-auto mb-4 opacity-50" />
            <p>No appointments found. Create your first appointment above.</p>
          </CardContent>
        </Card>
      </>
    );
  }

  return (
    <>
      <div className="flex items-center justify-between">
        <h2 className="text-2xl font-semibold tracking-tight">All Appointments</h2>
        <Button onClick={onRefresh} variant="outline" size="sm" disabled={loading}>
          <RefreshCw className={`h-4 w-4 ${loading ? 'animate-spin' : ''}`} />
        </Button>
      </div>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
        {appointments.map((appointment) => (
          <AppointmentCard key={appointment.id} appointment={appointment} />
        ))}
      </div>
    </>
  );
}

