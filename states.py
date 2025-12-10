from aiogram.fsm.state import State, StatesGroup

class ShiftStates(StatesGroup):
    shift_menu = State()  # Основное меню с параллельными действиями
    announcement_waiting_link = State()

class AdminStates(StatesGroup):
    admin_menu = State()
    adding_manager = State()
    deleting_manager = State()