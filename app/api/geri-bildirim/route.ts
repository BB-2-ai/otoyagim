export const dynamic = "force-dynamic";

const REPO = "BB-2-ai/otoyagim";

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
    `Kaynak: otoyagim.vercel.app görüş kutusu`,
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

// Son görüşler — açık depodan okunur, anahtar gerekmez
export async function GET() {
  try {
    const yanit = await fetch(
      `https://api.github.com/repos/${REPO}/issues?labels=geri-bildirim&state=all&per_page=5&sort=created&direction=desc`,
      {
        headers: { Accept: "application/vnd.github+json" },
        next: { revalidate: 120 },
      }
    );
    if (!yanit.ok) {
      return Response.json({ ok: true, gorusler: [] });
    }
    const kayitlar = (await yanit.json()) as Array<{
      title?: string;
      body?: string;
      created_at?: string;
    }>;
    const gorusler = kayitlar
      .filter((k) => k.body)
      .map((k) => {
        const mesaj = (k.body ?? "").split("\n---")[0].trim();
        const tarih = k.created_at ? k.created_at.slice(0, 10).split("-").reverse().join(".") : "";
        return { mesaj, tarih };
      })
      .filter((g) => g.mesaj.length > 0);
    return Response.json({ ok: true, gorusler });
  } catch {
    return Response.json({ ok: true, gorusler: [] });
  }
}
