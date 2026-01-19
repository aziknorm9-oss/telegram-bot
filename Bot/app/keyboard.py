from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton


number = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Telefon raqamni yuborish", request_contact=True)]
    ],
    resize_keyboard=True
)

location = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Manzil yuborish", request_location=True)]
    ],
    resize_keyboard=True
)

menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Menyu")],
],
    resize_keyboard=True,
    ReplyKeyboardRemove=True,
    one_time_keyboard=True

)

menuu = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Lavash", callback_data="lavash"), InlineKeyboardButton(text="Burger", callback_data="burger")],
    [InlineKeyboardButton(text="Hot-dog", callback_data="hot-dog"),InlineKeyboardButton(text="Fresh-fri", callback_data="fresh-fri") ],
    [InlineKeyboardButton(text="Coca-cola", callback_data="coca-cola")],
    [InlineKeyboardButton(text='SAVAT', callback_data='savat')]

],
    resize_keyboard=True,


)

amount = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="1", callback_data='1'), InlineKeyboardButton(text='2', callback_data='2')],
    [InlineKeyboardButton(text='3', callback_data='3'), InlineKeyboardButton(text='4', callback_data='4')],
    [InlineKeyboardButton(text='Back', callback_data='bak')]
],
    resize_keyboard=True
)

lav = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Mini lavash", callback_data="mini lavash"), InlineKeyboardButton(text="Big lavash", callback_data="big lavash")],
    [InlineKeyboardButton(text="Tovuqli lavash", callback_data="tovuqli lavash"), InlineKeyboardButton(text="Go'shli lavash", callback_data="go'shli lavash")],
    [InlineKeyboardButton(text="Back", callback_data="bak")],
],
    resize_keyboard = True)

burger = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Cheese burger", callback_data="cheese burger"), InlineKeyboardButton(text="Double burger", callback_data="double burger")],
    [InlineKeyboardButton(text="Classic burger", callback_data="classic burger"), InlineKeyboardButton(text="Chicken burger", callback_data="chicken burger")],
    [InlineKeyboardButton(text="Back", callback_data="bak")],
],
    resize_keyboard = True)

hotdog = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="American hot-dog", callback_data="american hot-dog"), InlineKeyboardButton(text="Spicy hot-dog", callback_data="spicy hot-dog")],
    [InlineKeyboardButton(text="Double hot-dog", callback_data="double hot-dog"), InlineKeyboardButton(text="Bacon hot-dog", callback_data="bacon hot-dog")],
    [InlineKeyboardButton(text="Back", callback_data="bak")],
],
    resize_keyboard = True)

fries = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Classic frie", callback_data="classic fri")],
    [InlineKeyboardButton(text="Back", callback_data="bak")],
],
    resize_keyboard = True)

cola = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Cola - 450 ml ", callback_data=" cola - 450 ml"), InlineKeyboardButton(text=" Cola - 750 ml cola", callback_data="cola - 750 ml")],
    [InlineKeyboardButton(text="Back", callback_data="bak")],
],
    resize_keyboard = True)

sav = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Savatni tozalash", callback_data="clear"), InlineKeyboardButton(text="Buyurtma berish", callback_data="buyy")],
    [InlineKeyboardButton(text="Back", callback_data='bak')]
])

back = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Back", callback_data="bck")]
])