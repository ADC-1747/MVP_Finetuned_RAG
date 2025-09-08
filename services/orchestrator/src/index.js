import express from "express";
import chatRoutes from "./routes/chat.js";

const app = express();
app.use(express.json());

// Register routes
app.use("/chat", chatRoutes);

app.get("/", (req, res) => {
  res.json({ message: "Middleware is running" });
});

// Start server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Middleware listening on port ${PORT}`);
});
