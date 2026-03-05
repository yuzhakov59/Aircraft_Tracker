from src.api import APIAdapter
from src.working_files import Add_get_del_files
from src.json_files import JsonSave


def main():
    """
        Функция взаимодействия с пользователем.
    """

    countr = input(
        """Здравствуйте!
Введите континент из списка в котором хотите посмотреть страны.
Европа, Азия, Африка, Северная Америка, Южная Америка: -
        """)

    if countr == "Европа":
        print("United Kingdom, France, Germany, Netherlands, Belgium, Luxembourg, Switzerland, Austria"
              "Norway, Sweden, Finland, Denmark, Iceland, Estonia, Latvia, Lithuania"
              "Spain, Portugal, Italy, Greece, Malta, Cyprus, Croatia, Slovenia"
              "Poland, Czech Republic, Slovakia, Hungary, Romania, Bulgaria, Russia, Ukraine, Belarus")
    elif countr == "Азия":
        print("China, Japan, South Korea, North Korea, Mongolia, Taiwan"
              "Thailand, Vietnam, Indonesia, Malaysia, Philippines, Singapore, Myanmar, Cambodia, Laos, Brunei"
              "India, Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan, Maldives"
              "Kazakhstan, Uzbekistan, Kyrgyzstan, Turkmenistan, Tajikistan"
              "Turkey, Iran, Iraq, Saudi Arabia, Israel, Jordan, Lebanon, UAE, Qatar, Kuwait, Oman, Yemen")
    elif countr == "Африка":
        print("Egypt, Morocco, Algeria, Tunisia, Libya, Sudan"
              "Nigeria, Ghana, Senegal, Ivory Coast, Mali, Niger, Burkina Faso"
              "Ethiopia, Kenya, Tanzania, Uganda, Rwanda, Somalia"
              "Democratic Republic of the Congo, Cameroon, Central African Republic, Chad"
              "South Africa, Namibia, Botswana, Zimbabwe, Mozambique, Angola")
    elif countr == "Северная Америка":
        print("United States, Canada, Mexico"
              "Guatemala, Honduras, El Salvador, Nicaragua, Costa Rica, Panama, Belize"
              "Cuba, Dominican Republic, Haiti, Jamaica, Bahamas, Puerto Rico")
    elif countr == "Южная Америка":
        print("Brazil, Argentina, Colombia, Peru, Venezuela, Chile, Ecuador,"
              " Bolivia, Paraguay, Uruguay, Guyana, Suriname")
    else:
        print("Введен не корректный континент")

    country = input("Введите страну из списка: ")
    country_all = APIAdapter()
    user_data = country_all.get_aeroplanes(country)
    json_saver = JsonSave()
    json_saver.save_json(user_data)
    add_files = Add_get_del_files(user_data)
    add_files.add_file(user_data)

    top_n = int(input("Введите количество самолетов для вывода в топ N: "))
    data = []

    for item in user_data["states"]:
        if item[7] is not None:
            data.append(item)

    sorted_data = sorted(data, key=lambda x: x[7], reverse=True)
    for i in range(int(top_n)):
        print(sorted_data[i])

    country_registration = input("Получить самолеты по стране их регистрации: ")
    for item in user_data["states"]:
        if item[2] == country_registration:
            print(item)


if __name__ == "__main__":
    main()
