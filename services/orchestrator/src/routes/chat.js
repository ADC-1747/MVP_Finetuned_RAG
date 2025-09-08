import express from "express";
import { handleChat } from "../services/backendServices.js";

const router = express.Router();

router.post("/", handleChat);

export default router;
