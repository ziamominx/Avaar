import { ImageResponse } from "next/og";

export const size = { width: 1200, height: 630 };
export const contentType = "image/png";
export const alt = "Persona AI — Film once. Speak forever.";

export default function OpengraphImage() {
  return new ImageResponse(
    (
      <div
        style={{
          width: "100%",
          height: "100%",
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          padding: "80px",
          background:
            "linear-gradient(135deg, #050506 0%, #0f0f13 60%, #1a1433 100%)",
          color: "#ffffff",
        }}
      >
        <div
          style={{
            fontSize: 28,
            letterSpacing: 8,
            textTransform: "uppercase",
            color: "#9a80ff",
          }}
        >
          PERSONA AI
        </div>
        <div
          style={{
            display: "flex",
            flexDirection: "column",
            marginTop: 28,
            fontSize: 78,
            fontWeight: 800,
            lineHeight: 1.05,
            textTransform: "uppercase",
          }}
        >
          Film once.
          <br />
          Speak forever.
        </div>
        <div style={{ marginTop: 32, fontSize: 30, color: "#9a9aad" }}>
          AI avatar studio · by Abhishek &amp; Zia
        </div>
      </div>
    ),
    size,
  );
}
