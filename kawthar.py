import random

choices = ["حجرة", "ورقة", "مقص"]

print("مرحباً بك في لعبة حجرة ورقة مقص!")
print("اكتب اختيارك: حجرة - ورقة - مقص")

try:
    user_choice = input("اختيارك: ").strip()

    if user_choice not in choices:
        raise ValueError(" اختيار غير صحيح! يجب أن تختار: حجرة أو ورقة أو مقص.")

    # اختيار الكمبيوتر
    computer_choice = random.choice(choices)
    print(f" الكمبيوتر اختار: {computer_choice}")

    # تحديد الفائز
    if user_choice == computer_choice:
        print(" تعادل!")
    elif (
        (user_choice == "حجرة" and computer_choice == "مقص") or
        (user_choice == "ورقة" and computer_choice == "حجرة") or
        (user_choice == "مقص" and computer_choice == "ورقة")
    ):
        print(" لقد فزت!")
    else:
        print(" خسرت! حظاً أوفر المرة القادمة.")

except ValueError as e:
    print(e)

except Exception as e:
    # هذا يمسك أي خطأ غير متوقع
    print(f"حدث خطأ غير متوقع: {e}")
