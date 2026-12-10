export const dynamic = "force-dynamic";

const REPO = "BB-2-ai/dogruyag";

export async function POST(request: Request) {
  let govde: { mesaj?: unknown; iletisim?: unknown; web?: unknown };
  try {
    govde = await request.json();
  } catch {
    return Response.json(
      { ok: false, hata: "İstek okunamadı." },
      { status: 400 }
    );
  }

  // Gizlenmiş spam alanı — doldurulmuşsa sessizce "başarılı" dön
  if (typeof govde.web === "string" && govde.web.length > 0) {
    return Response.json({ ok: true });
  }

  const mesaj = typeof govde.mesaj === "string" ? govde.mesaj.trim() : "";
  const iletisim =
    typeof govde.iletisim === "string" ? govde.iletisim.trim() : "";

  if (mesaj.length < 3 || mesaj.length > 2000) {
    return Response.json(
      { ok: false, hata: "Görüşünüz 3 ile 2000 karakter arasında olmalı." },
      { status: 400 }
    );
  }

  const token = process.env.GITHUB_TOKEN;
  if (!token) {
    return Response.json(
      { ok: false, hata: "Kayıt sistemi şu an kapalı; sonra deneyin." },
      { status: 500 }
    );
  }

  const kesik = mesaj.length > 80 ? `${mesaj.slice(0, 77)}...` : mesaj;
  const baslik = `Görüş: ${kesik.replace(/[\r\n]+/g, " ")}`;
  const icerik = [
    mesaj,
    "",
    "---",
    `İletişim: ${iletisim || "belirtilmedi"}`,
    `Tarih: ${new Date().toISOString()}`,
    `Kaynak: dogruyag.vercel.app görüş kutusu`,
  ].join("\n");

  try {
    const yanit = await fetch(`https://api.github.com/repos/${REPO}/issues`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        Accept: "application/vnd.github+json",
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        title: baslik,
        body: icerik,
        labels: ["geri-bildirim"],
      }),
    });

    if (!yanit.ok) {
      return Response.json(
        { ok: false, hata: "Kayıt alınamadı; sonra deneyin." },
        { status: 502 }
      );
    }
    return Response.json({ ok: true });
  } catch {
    return Response.json(
      { ok: false, hata: "Bağlantı hatası; sonra deneyin." },
      { status: 502 }
    );
  }
}
