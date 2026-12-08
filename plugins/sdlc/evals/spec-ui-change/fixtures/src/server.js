// Clinic portal: one Express service in front of one PostgreSQL database.
// Modules under src/modules/<name> own their routes and their tables.
// Patient-facing pages are static HTML in public/, calling the JSON API with fetch.
import express from "express";
import { appointmentsRouter } from "./modules/appointments/routes.js";
import { patientsRouter } from "./modules/patients/routes.js";

const app = express();
app.use(express.json());
app.use(express.static("public"));
app.use("/v1/appointments", appointmentsRouter);
app.use("/v1/patients", patientsRouter);
app.listen(process.env.PORT ?? 8080);
