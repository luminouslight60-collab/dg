# app.py
import streamlit as st
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, FancyBboxPatch
import io

# ---- Sayfa ayarları
st.set_page_config(page_title="Doğum Günü Kutlama", page_icon="🎂", layout="centered")

# ---- Pasta çizimi
def draw_cake(age: int, name: str, message: str):
    # Renkler
    colors = {
        "bg": "#fff5f9",
        "plate": "#f1d6ff",
        "bottom": "#ffb3c7",   # pembe alt kat
        "top": "#d1b3ff",      # mor üst kat
        "icing": "#ffffff",
        "candle": "#6a5acd",
        "flame1": "#ffb300",
        "flame2": "#ff6d00",
    }

    cake_width = 12
    cake_height = 6
    margin = 2

    fig, ax = plt.subplots(figsize=(10, 8))
    ax.set_xlim(0, cake_width + 2 * margin)
    ax.set_ylim(0, cake_height + 2 * margin + 4)
    ax.axis("off")
    ax.set_facecolor(colors["bg"])

    # Tabak
    plate = FancyBboxPatch(
        (margin - 0.5, margin - 0.8),
        cake_width + 1.0,
        1.2,
        boxstyle="round,pad=0.2,rounding_size=0.6",
        linewidth=0,
        facecolor=colors["plate"],
    )
    ax.add_patch(plate)

    base_x, base_y = margin, margin

    # Alt kat
    ax.add_patch(Rectangle((base_x, base_y),
                           cake_width, cake_height * 0.5,
                           color=colors["bottom"]))

    # Üst kat
    ax.add_patch(Rectangle((base_x + cake_width * 0.08, base_y + cake_height * 0.5),
                           cake_width * 0.84, cake_height * 0.4,
                           color=colors["top"]))

    # Üst kat kreması
    ax.add_patch(Rectangle((base_x + cake_width * 0.08, base_y + cake_height * 0.9),
                           cake_width * 0.84, 0.2,
                           color=colors["icing"]))

    # Mumlar
    top_y = base_y + cake_height * 0.9 + 0.2
    candle_count = max(0, age)
    usable_width = cake_width * 0.8
    start_x = base_x + cake_width * 0.1
    spacing = usable_width / max(1, candle_count)
    candle_w = 0.25
    candle_h = 1.2

    for i in range(candle_count):
        cx = start_x + spacing * i + (spacing - candle_w) / 2
        ax.add_patch(Rectangle((cx, top_y), candle_w, candle_h, color=colors["candle"]))
        ax.add_line(plt.Line2D([cx + candle_w/2, cx + candle_w/2],
                               [top_y + candle_h, top_y + candle_h + 0.15],
                               linewidth=1, color="black"))
        flame_center_x = cx + candle_w / 2
        flame_center_y = top_y + candle_h + 0.3
        ax.add_patch(Circle((flame_center_x, flame_center_y), 0.12, color=colors["flame2"], alpha=0.9))
        ax.add_patch(Circle((flame_center_x, flame_center_y + 0.08), 0.08, color=colors["flame1"], alpha=0.9))

    # Yazılar
    ax.text(margin + cake_width/2, base_y - 0.2,
            message, ha="center", va="top", fontsize=14)

    return fig

# ---- İsim ve yaş sabit
name = "Betül"
age = 19
message = "İyi ki doğdun Betüşş! Nice mutlu yaşlara "

st.title("🎂 Betül'ün Doğum Günü")

# Site açılır açılmaz balon çıksın
st.balloons()

# Pasta çizimi
fig = draw_cake(age, name, message)
st.pyplot(fig, use_container_width=True)

# PNG indirme
buf = io.BytesIO()
fig.savefig(buf, format="png", dpi=200, bbox_inches="tight")
st.download_button("📥 Pastayı PNG olarak indir",
                   data=buf.getvalue(),
                   file_name="dogum_gunu_pastasi.png",
                   mime="image/png")