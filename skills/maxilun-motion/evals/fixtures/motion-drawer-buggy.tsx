"use client";

import * as React from "react";
import { motion } from "framer-motion";

export function BuggyDrawer({ open }: { open: boolean }) {
  const [spot, setSpot] = React.useState({ x: 0, y: 0 });
  return (
    <motion.div
      animate={{ width: open ? 360 : 0 }}
      onMouseMove={(e) => setSpot({ x: e.clientX, y: e.clientY })}
      style={{ willChange: "transform, opacity, filter", left: spot.x }}
      className="fixed inset-y-0 right-0 bg-slate-900"
    >
      Drawer body
    </motion.div>
  );
}

