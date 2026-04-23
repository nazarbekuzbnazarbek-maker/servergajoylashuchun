import asyncio
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

# --- SOZLAMALAR ---
API_TOKEN = '8422487557:AAEiLI_tyO-Vk0cDLGMmwwE6AmDl7gb7His'
ADMIN_ID = 8052376816  # O'zingizning Telegram ID raqamingizni yozing

bot = Bot(token=API_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    await message.answer("Mice Clicker botiga xush kelibsiz! To'lov chekini rasm ko'rinishida yuboring.")


# 1. FOYDALANUVCHIDAN CHEK QABUL QILISH
@dp.message(F.photo)
async def handle_screenshot(message: types.Message):
    user = message.from_user

    # Adminga yuborish uchun tugmalar yasaymiz
    builder = InlineKeyboardBuilder()
    builder.row(
        types.InlineKeyboardButton(text="✅ Tasdiqlash", callback_data=f"pay_ok_{user.id}"),
        types.InlineKeyboardButton(text="❌ Soxta chek", callback_data=f"pay_fake_{user.id}")
    )

    # Adminga chekni yuboramiz
    caption = f"🔔 **Yangi to'lov!**\n👤 Ism: {user.full_name}\n🆔 ID: `{user.id}`\nUsername: @{user.username}"

    await bot.send_photo(
        chat_id=ADMIN_ID,
        photo=message.photo[-1].file_id,
        caption=caption,
        reply_markup=builder.as_markup(),
        parse_mode="Markdown"
    )

    await message.answer("Rahmat! Chekingiz adminga yuborildi. Tekshiruvdan so'ng xabar beramiz. ✅")


# 2. ADMIN TUGMALARINI BOSGANDA ISHLAYDIGAN QISM
@dp.callback_query(F.data.startswith("pay_"))
async def process_payment_callback(callback: types.CallbackQuery):
    data = callback.data.split("_")
    action = data[1]  # 'ok' yoki 'fake'
    target_id = int(data[2])  # Foydalanuvchi ID si

    if action == "ok":
        # Foydalanuvchiga xabar
        await bot.send_message(target_id, "🎉 To'lov tasdiqlandi! Hisobingizga Mice qo'shildi.")
        # Adminga xisobot
        await callback.message.edit_caption(caption=callback.message.caption + "\n\n✅ **TO'LOV QABUL QILINDI**")
        # Bu yerda siz uchun foydalanuvchi ID sini qaytaradi
        print(f"Coin qo'shish kerak bo'lgan ID: {target_id}")

    elif action == "fake":
        # Foydalanuvchiga xabar
        await bot.send_message(target_id, "⚠️ To'lov tasdiqlanmadi. Soxta chek yuborilgani aniqlandi!")
        # Adminga xisobot
        await callback.message.edit_caption(caption=callback.message.caption + "\n\n❌ **SOXTA CHEK RAD ETILDI**")

    await callback.answer()


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())