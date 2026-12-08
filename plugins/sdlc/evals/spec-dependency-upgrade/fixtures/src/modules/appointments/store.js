// Data access for the appointments schema.
import pg from "pg";

const pool = new pg.Pool();

export async function findAppointments({ id, clinicId }) {
  const { rows } = await pool.query(
    "select * from appointments.appointment where ($1::uuid is null or id = $1) and clinic_id = $2",
    [id ?? null, clinicId],
  );
  return rows;
}

export async function findAttachment(appointmentId, path) {
  const { rows } = await pool.query(
    "select mime_type as \"mimeType\", body from appointments.attachment where appointment_id = $1 and path = $2",
    [appointmentId, path],
  );
  return rows[0];
}
