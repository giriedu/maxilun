"use client";

import * as React from "react";
import { motion } from "framer-motion";

export default function LeakyOrdersPage() {
  const [now] = React.useState(() => new Date().toLocaleTimeString());
  return (
    <motion.main initial={{ opacity: 0 }} animate={{ opacity: 1 }}>
      <h1>Orders at {now}</h1>
    </motion.main>
  );
}

