const express = require("express");
const axios = require("axios");
const cors = require("cors");

const app = express();
app.use(cors());
app.use(express.json());

const PORT = 5000;

// route
app.get("/datasets", async (req, res) => {
  try {
    const response = await axios.get("https://loadqa.ndapapi.com/v1/openapi/getdetails");
    res.json(response.data);
  } catch (error) {
    res.status(500).json({ error: "Failed to fetch NDAP data" });
  }
});

// start server
app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});