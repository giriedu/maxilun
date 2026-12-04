import React, { useEffect, useState } from "react";

export const BadVideoScene: React.FC = () => {
  const [tick, setTick] = useState(0);
  useEffect(() => {
    const id = setTimeout(() => setTick(Math.random()), 250);
    return () => clearTimeout(id);
  }, []);
  return <div style={{ opacity: tick }}>Unseeded flicker frame</div>;
};

