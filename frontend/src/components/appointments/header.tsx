import { Button } from '@/components/ui/button';
import { Plus } from 'lucide-react';

interface HeaderProps {
  onNewAppointment: () => void;
}

export function Header({ onNewAppointment }: HeaderProps) {
  return (
    <div className="flex items-center justify-between">
      <div className="space-y-1">
        <h1 className="text-4xl font-bold tracking-tight">Appointments</h1>
        <p className="text-muted-foreground">Simple appointments app.</p>
      </div>
      <Button size="lg" onClick={onNewAppointment}>
        <Plus className="mr-2 h-4 w-4" />
        New Appointment
      </Button>
    </div>
  );
}

