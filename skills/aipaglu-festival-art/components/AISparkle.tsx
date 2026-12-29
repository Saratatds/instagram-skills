import React, { useId } from "react";

/** Generic four-point "AI sparkle" in marigold → electric blue. */
export const AISparkle: React.FC<{
  size: number;
  rotate?: number;
  glow?: number;
}> = ({ size, rotate = 0, glow = 0 }) => {
  const id = "spk" + useId().replace(/[^a-zA-Z0-9]/g, "");
  return (
    <svg
      width={size}
      height={size}
      viewBox="-50 -50 100 100"
      style={{
        rotate: `${rotate}deg`,
        overflow: "visible",
        filter: glow
          ? `drop-shadow(0 0 ${glow}px rgba(242,193,78,0.8))`
          : undefined,
      }}
    >
      <defs>
        <linearGradient
          id={id}
          x1="-50"
          y1="-50"
          x2="50"
          y2="50"
          gradientUnits="userSpaceOnUse"
        >
          <stop offset="0" stopColor="#FFE8A3" />
          <stop offset="0.5" stopColor="#F2C14E" />
          <stop offset="1" stopColor="#5E8BFF" />
        </linearGradient>
      </defs>
      <path
        d="M 0 -50 C 4 -18, 18 -4, 50 0 C 18 4, 4 18, 0 50 C -4 18, -18 4, -50 0 C -18 -4, -4 -18, 0 -50 Z"
        fill={`url(#${id})`}
      />
    </svg>
  );
};
