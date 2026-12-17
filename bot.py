
import os
from urllib.parse import quote_plus
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")

WELCOME = """
🚗 FUSION PARTS GEORGIA

Ford Fusion 1.5 / 2.0 / 2.5

Aradığın parçayı mesaj olarak yaz.

Örnek:
• 2.0 hibrit şanzıman
• Fren vakum hortumu
• ABS sensörü
• Direksiyon kutusu
• Motor takozu

Gürcistan'daki parça kaynaklarında arayacağız.
"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME)

async def search(update: Update, context: ContextTypes.DEFAULT_TYPE):
    part = update.message.text.strip()

    if len(part) < 2:
        await update.message.reply_text("Lütfen parça adını yaz.")
        return

    query = f"Ford Fusion {part}"

    google_url = (
        "https://www.google.com/search?q="
        + quote_plus("site:allautoparts.ge " + query)
    )

    site_url = "https://allautoparts.ge/en/"

    await update.message.reply_text(
        f"🔎 Aranacak parça: {query}\n\n"
        "🇬🇪 Gürcistan kaynakları:\n\n"
        f"🔗 İlan araması:\n{google_url}\n\n"
        f"🔗 All Auto Parts:\n{site_url}\n\n"
        "Bu ilk sürümde arama bağlantıları hazırlanıyor. "
        "Henüz otomatik fiyat ve fotoğraf toplama etkin değil."
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN ayarlanmamış!")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, search)
    )

    print("Fusion Parts Georgia çalışıyor...")
    app.run_polling()

if __name__ == "__main__":
    main()
