from aiogram import Router, F
from aiogram.types import CallbackQuery, Message
from aiogram.fsm.context import FSMContext
from database import is_manager
from keyboards.manager_kb import get_main_menu
from states import ShiftStates
from utils import get_current_time, format_time, format_duration, format_date
from config import REPORT_CHAT_ID
from aiogram import Bot

router = Router()

# ───────────────────── БЕЗОПАСНАЯ ОТПРАВКА В ОТЧЁТНЫЙ ЧАТ ─────────────────────
async def send_report(bot: Bot, text: str):
    escape_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    for ch in escape_chars:
        text = text.replace(ch, f'\\{ch}')
    
    try:
        await bot.send_message(
            chat_id=REPORT_CHAT_ID,
            text=text,
            parse_mode="MarkdownV2",
            disable_web_page_preview=True
        )
    except Exception as e:
        await bot.send_message(REPORT_CHAT_ID, f"ОТЧЁТ:\n{text}")

@router.callback_query(ShiftStates.shift_menu, F.data == "open_shift")
async def open_shift(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    if data.get("shift_start"):
        await callback.answer("Смена уже открыта!")
        return
    now = get_current_time()
    await state.update_data(shift_start=now)
    username = callback.from_user.username or "unknown"
    full_name = callback.from_user.full_name
    text = f"Менеджер @{username} ({full_name}) открыл смену\nДата: {format_date(now)}\nВремя: {format_time(now)}"
    await send_report(bot, text)
    await callback.message.edit_reply_markup(reply_markup=get_main_menu(data.get("tasks", {})))
    await callback.answer("Смена открыта. Теперь доступны действия.")

@router.callback_query(ShiftStates.shift_menu, F.data.startswith("start_"))
async def start_task(callback: CallbackQuery, state: FSMContext, bot: Bot):
    task_name = callback.data.replace("start_", "")
    data = await state.get_data()
    tasks = data.get("tasks", {})
    if task_name in tasks and not tasks[task_name].get("end"):
        await callback.answer("Задача уже начата!")
        return
    now = get_current_time()
    tasks[task_name] = {"start": now, "end": None}
    await state.update_data(tasks=tasks)
    username = callback.from_user.username
    text = f"Начал {task_name.replace('_', ' ')}\n@{username} │ {format_time(now)}"
    await send_report(bot, text)
    await callback.message.edit_reply_markup(reply_markup=get_main_menu(tasks))
    await callback.answer("Задача начата!")

@router.callback_query(ShiftStates.shift_menu, F.data.startswith("finish_"))
async def finish_task(callback: CallbackQuery, state: FSMContext, bot: Bot):
    task_name = callback.data.replace("finish_", "")
    data = await state.get_data()
    tasks = data.get("tasks", {})
    if task_name not in tasks or tasks[task_name].get("end"):
        await callback.answer("Задача не начата или уже завершена!")
        return
    now = get_current_time()
    start = tasks[task_name]["start"]
    tasks[task_name]["end"] = now
    await state.update_data(tasks=tasks)
    username = callback.from_user.username
    text = f"Закончил {task_name.replace('_', ' ')}\n@{username} │ {format_time(now)}\nДлительность: {format_duration(start, now)}"
    await send_report(bot, text)
    await callback.message.edit_reply_markup(reply_markup=get_main_menu(tasks))
    await callback.answer("Задача завершена!")

@router.callback_query(ShiftStates.shift_menu, F.data == "start_announcement")
async def start_announcement(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    tasks = data.get("tasks", {})
    if "announcement" in tasks and not tasks["announcement"].get("end"):
        await callback.answer("Объявление уже начато!")
        return
    now = get_current_time()
    tasks["announcement"] = {"start": now, "end": None}
    await state.update_data(tasks=tasks)
    username = callback.from_user.username
    text = f"Начало выкладки объявления\n@{username} │ {format_time(now)}\nЖдёт ссылку"
    await send_report(bot, text)
    await state.set_state(ShiftStates.announcement_waiting_link)
    await callback.message.answer("Отправьте ссылку на объявление.")
    await callback.answer()

@router.message(ShiftStates.announcement_waiting_link)
async def receive_link(message: Message, state: FSMContext, bot: Bot):
    now = get_current_time()
    data = await state.get_data()
    tasks = data.get("tasks", {})
    start = tasks["announcement"]["start"]
    tasks["announcement"]["end"] = now
    await state.update_data(tasks=tasks)
    username = message.from_user.username
    link = message.text
    text = f"Объявление выложено\n@{username} │ {format_time(now)}\nСсылка: {link}\nДлительность: {format_duration(start, now)}"
    await send_report(bot, text)
    await state.set_state(ShiftStates.shift_menu)
    await message.answer("Ссылка получена. Возвращаемся в меню.", reply_markup=get_main_menu(tasks))

@router.callback_query(ShiftStates.shift_menu, F.data == "close_shift")
async def close_shift(callback: CallbackQuery, state: FSMContext, bot: Bot):
    data = await state.get_data()
    shift_start = data.get("shift_start")
    if not shift_start:
        await callback.answer("Смена не открыта!")
        return
    now = get_current_time()
    username = callback.from_user.username
    full_name = callback.from_user.full_name
    total_duration = format_duration(shift_start, now)
    tasks = data.get("tasks", {})
    report = f"Менеджер @{username} ({full_name}) закрыл смену\nДата: {format_date(now)}\nВремя закрытия: {format_time(now)}\nОбщая длительность смены: {total_duration}\n─────────────────────────────\nКраткий отчёт за смену:\n"
    for task, info in tasks.items():
        if info["end"]:
            report += f"{task.replace('_', ' ')}: {format_duration(info['start'], info['end'])}\n"
        else:
            report += f"{task.replace('_', ' ')}: не завершено (начато в {format_time(info['start'])})\n"
    await send_report(bot, report)
    await state.clear()
    await callback.message.edit_reply_markup(reply_markup=None)
    await callback.message.answer("Смена закрыта. Для новой смены /start")
    await callback.answer()