import { Router } from "express";
import { findAppointments, findAttachment } from "./store.js";

// Routes for the appointments module; its tables live in the appointments schema.
export const appointmentsRouter = Router();

appointmentsRouter.get("/:id?", async (req, res, next) => {
  try {
    const clinicId = req.param("clinicId");
    const appointments = await findAppointments({ id: req.params.id, clinicId });
    if (appointments.length === 0) return res.send(404);
    res.json(appointments);
  } catch (error) {
    next(error);
  }
});

appointmentsRouter.get("/:id/attachments/*", async (req, res, next) => {
  try {
    const attachment = await findAttachment(req.params.id, req.params[0]);
    if (!attachment) return res.send(404);
    res.type(attachment.mimeType).send(attachment.body);
  } catch (error) {
    next(error);
  }
});
