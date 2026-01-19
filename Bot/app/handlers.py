from aiogram import Router, F
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery, FSInputFile

from app import keyboard as kb


router = Router()


class Register(StatesGroup):
    number = State()
    location = State()
    product = State()
    amount = State()
    price = State()
    cart = State()
    total = State()

Foods = {
    "mini lavash": 25000,
    "big lavash": 33000,
    "tovuqli lavash": 23000,
    "go'shli lavash": 35000,
    "chese burger": 28000,
    "double burger": 33000,
    "classic burger": 30000,
    "chicken burger": 26000,
    "american hot-dog": 25000,
    "spicy hot-dog": 26500,
    "double hot-dog": 28000,
    "bacon hot-dog": 26500,
    "classic fri": 16000,
    "cola - 450 ml": 8000,
    "cola - 750 ml": 10000
}


@router.message(CommandStart())
async def command_start(message: Message, state: FSMContext):
    await message.answer("EVOS | botiga xush kelibsiz! ")
    await message.answer(
        "Telefon raqamingizni yuboring!",
        reply_markup=kb.number
    )
    await state.set_state(Register.number)


@router.message(Register.number)
async def number_cmd(message: Message, state: FSMContext):
    await state.update_data(number=message.text)

    await message.answer("Raqamingiz qabul qilindi")
    await message.answer(
        "Manzilingizni yuboring",
        reply_markup=kb.location
    )
    await state.set_state(Register.location)


@router.message(Register.location)
async def location_cmd(message: Message, state: FSMContext):
    loc = f"{message.location.latitude}, {message.location.longitude}"
    await state.update_data(location=loc)

    data = await state.get_data()
    text = f"Manzilingiz qabul qilindi:\n{data['location']}"

    await message.answer(text, reply_markup=kb.menu)
    await state.clear()




@router.message(F.text == "Menyu")
async def menu_cmd(message: Message):
    await message.answer("[   Asosiy menyudasiz  ]\n\n\n——— .MENYU. ———", reply_markup=kb.menuu)


@router.callback_query()
async def callback(query: CallbackQuery, state: FSMContext):
    if query.data == 'lavash':
        await query.message.edit_text('Qanday lavash kerak', reply_markup=kb.lav)
    elif query.data == 'mini lavash':
        photo = FSInputFile("app./img./mini.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == 'big lavash':
        photo = FSInputFile("app./img./big.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == 'tovuqli lavash':
        photo = FSInputFile("app./img./chic.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "go'shli lavash":
        photo = FSInputFile("app./img./gosh.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)


    elif query.data == 'burger':
        await query.message.edit_text("Qanday burger kerak", reply_markup=kb.burger)
    elif query.data == "cheese burger":
        photo = FSInputFile("app./img./cheese.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "double burger":
        photo = FSInputFile("app./img./dd.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "classic burger":
        photo = FSInputFile("app./img./classic.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "chicken burger":
        photo = FSInputFile("app./img./chicken.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)


    elif query.data == 'hot-dog':
        await query.message.edit_text("Qanday hot-dog kerak", reply_markup=kb.hotdog)
    elif query.data == "american hot-dog":
        photo = FSInputFile("app./img./american.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "spicy hot-dog":
        photo = FSInputFile("app./img./spicy.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "double hot-dog":
        photo = FSInputFile("app./img./d.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "bacon hot-dog":
        photo = FSInputFile("app./img./bacon.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)


    elif query.data == 'fresh-fri':
        await query.message.edit_text("Savatga tushurish uchun bosing", reply_markup=kb.fries)
    elif query.data == "classic fri":
        photo = FSInputFile("app./img./classicfri.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)


    elif query.data == 'coca-cola':
        await query.message.edit_text("Qanaqa cola kerak", reply_markup=kb.cola)
    elif query.data == "cola - 450 ml":
        photo = FSInputFile("app./img./450.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)
    elif query.data == "cola - 750 ml":
        photo = FSInputFile("app./img./750.jpg")
        await query.message.answer_photo(photo=photo, caption='Nechta olasiz?\n\nmiqdorni son bilan kiriting\n(masalan: 2)', reply_markup=kb.back)
        await state.update_data(food=query.data)
        await state.set_state(Register.amount)


    elif query.data == 'bck':
        await query.message.answer("——— Asosiy menyudasiz ———", reply_markup=kb.menuu)
    elif query.data == 'clear':
        await state.update_data(cart={})
        await query.message.edit_text("——— Savat tozalandi ———", reply_markup=kb.back)
    elif query.data == "buyy":
        await query.message.edit_text("Buyurtmangiz tez oradan yetkazib beriladi")
    elif query.data == 'bak':
        await query.message.edit_text("——— Asosiy menyudasiz ———", reply_markup=kb.menuu)
    elif query.data == 'bak':
        await query.message.edit_text("——— Asosiy menyudasiz ———", reply_markup=kb.menuu)





    elif query.data == 'savat':
        data = await state.get_data()
        cart = data.get("cart", {})

        if not cart:
            await  query.message.edit_text("Savatingiz bo'sh", reply_markup=kb.back)
            return

        text = "Savatingiz:\n\n"
        total_sum = 0

        for food, count in cart.items():
            price = Foods.get(food, 0)
            item_sum = count * price
            total_sum += item_sum

            text += f"{food} - {count} ta * {price} som = {item_sum} som \n"

        text += f"\nJami: {total_sum} som"

        await query.message.answer(text=text, reply_markup=kb.sav)




@router.message(Register.amount)
async def amount_cmd(message: Message, state: FSMContext):
    try:
        amount = int(message.text)
        if amount <= 0:
            await message.answer("1 dan katta son tanlang")
            return
    except ValueError:
        await message.answer("Raqam kiriting")
        return

    data = await state.get_data()
    food = data.get("food")
    if not food:
        await message.answer("Taomni tanlang")
        return

    cart = data.get("cart", {})
    if food in cart:
        cart[food] += amount
    else:
        cart[food] = amount

    await state.update_data(cart=cart)

    await message.answer(f"{food} -- {amount} ta savatga qo'shildi", reply_markup=kb.back)