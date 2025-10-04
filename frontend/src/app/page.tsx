'use client';

import { useState, useEffect } from 'react';
import { getAppointments, createAppointment } from '@/lib/api';
import { Appointment, CreateAppointmentData } from '@/types/appointment';
import { Header, AppointmentList, CreateAppointmentDialog } from '@/components/appointments';

export default function Home() {
  const [appointments, setAppointments] = useState<Appointment[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [dialogOpen, setDialogOpen] = useState(false);

  const fetchAppointments = async () => {
    try {
      setLoading(true);
      setError(null);
      const data = await getAppointments();
      setAppointments(data);
    } catch (err) {
      setError('Failed to load appointments');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    fetchAppointments();
  }, []);

  const handleCreateAppointment = async (data: CreateAppointmentData) => {
    await createAppointment(data);
    await fetchAppointments();
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-neutral-50 to-neutral-100 dark:from-neutral-950 dark:to-neutral-900 p-4 sm:p-8">
      <div className="max-w-6xl mx-auto space-y-8">
        <Header onNewAppointment={() => setDialogOpen(true)} />

        {error && (
          <div className="bg-destructive/10 border border-destructive/20 text-destructive px-4 py-3 rounded-lg text-sm">
            {error}
          </div>
        )}

        <div className="space-y-4">
          <AppointmentList
            appointments={appointments}
            loading={loading}
            onRefresh={fetchAppointments}
          />
        </div>

        <CreateAppointmentDialog
          open={dialogOpen}
          onOpenChange={setDialogOpen}
          onCreateAppointment={handleCreateAppointment}
        />
      </div>
    </div>
  );
}
