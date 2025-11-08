from helpers import generate_random_string


def generate_creds_for_registration():
    email = f"{generate_random_string(12)}@gumail.com"
    password = generate_random_string(12)
    name = generate_random_string(12)
    return {
        "email": email,
        "password": password,
        "name": name
    }

order_with_correct_ingredients = {
    "ingredients": [
                "61c0c5a71d1f82001bdaaa6d",
                "61c0c5a71d1f82001bdaaa72"
            ]
}


ingredient_modal_title = "Детали ингредиента"
success_modal_text_for_check = "Ваш заказ начали готовить"