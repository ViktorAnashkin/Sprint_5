from selenium.webdriver.common.by import By

class AllLocators:
    # Поле ввода имени в форме регистрации
    USERNAME_INPUT = (By.XPATH, ".//label[text()='Имя']/..//input")

    # Поле ввода email в форме регистрации и авторизации
    EMAIL_INPUT = (By.XPATH, ".//label[text()='Email']/..//input")

    # Поле ввода пароля в форме регистрации и авторизации
    PASSWORD_INPUT = (By.XPATH, ".//label[text()='Пароль']/..//input")

    # Кнопка "зарегистрироваться"
    BUTTON_CHECKIN = (By.XPATH, ".//button[text()='Зарегистрироваться']")

    # Кнопка "Войти"
    BUTTON_LOGIN = (By.XPATH, "//button[text()='Войти']")

    # Кнопка "Войти в аккаунт" на главной странице
    BUTTON_LOGIN_ACCOUNT = (By.XPATH, "//button[text()='Войти в аккаунт']")

    # Кнопка "Выйти"
    BUTTON_LOGOUT = (By.XPATH, "//button[text()='Выход']")

    # Текст "Восстановить пароль"
    TEXT_RECOVERY_PASSWORD = (By.XPATH, ".//a[text()='Восстановить пароль']")

    # Текст "войти"
    TEXT_LOGIN = (By.XPATH, "//a[text()='Войти']")

    # Текст "Зарегистрироваться"
    TEXT_CHECKIN = (By.XPATH, "//a[text()='Зарегистрироваться']")

    # Текст "Личный кабинет"
    TEXT_PERSONAL_ACCOUNT = (By.XPATH, "//p[text()='Личный Кабинет']")

    # Текст "Соберите бургер"
    TEXT_ASSEMBLE_BURGER = (By.XPATH, ".//h1[text()='Соберите бургер']")

    # Текст "Конструктор"
    TEXT_CONSTRUCTOR = (By.XPATH, "//p[text()='Конструктор']")

    # Текст "Булки" в конструкторе
    TEXT_SECTION_ROLLS = (By.XPATH, "//span[text()='Булки']")

    # Текст "Соусы" в конструкторе
    TEXT_SECTION_SAUCES = (By.XPATH, "//span[text()='Соусы']")

    # Текст "Начинки" в конструкторе
    TEXT_SECTION_FILLINGS = (By.XPATH, "//span[text()='Начинки']")

    # Изображение "Флюоресцентная булка R2-D3" в конструкторе
    IMAGE_ROLLS_R2D3 = (By.XPATH, "//img[@alt='Флюоресцентная булка R2-D3']")

    # Изображение "Соус с шипами Антарианского плоскоходца" в конструкторе
    IMAGE_SAUCE_ANTARIAN = (By.XPATH, "//img[@alt='Соус с шипами Антарианского плоскоходца']")

    # Изображение "Сыр с астероидной плесенью" в конструкторе
    IMAGE_FILLING_CHEESE_ASTEROID = (By.XPATH, "//img[@alt='Сыр с астероидной плесенью']")

    # Всплывающее сообщение "Некорректный пароль" при вводе некорректного пароля во время регистрации
    MESSAGE_INVALID_PASSWORD = (By.XPATH, ".//p[@class='input__error text_type_main-default']")

    # Логотип сайта
    LOGOTIP = (By.CSS_SELECTOR, 'div.AppHeader_header__logo__2D0X2')

    # Выбран раздел "Булки"
    SECTION_ROLLS_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc') and .//span[text()='Булки']]")

    # Выбран раздел "Соусы"
    SECTION_SAUCES_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc') and .//span[text()='Соусы']]")

    # Выбран раздел "Начинки"
    SECTION_FILLINGS_ACTIVE = (By.XPATH, "//div[contains(@class, 'tab_tab_type_current__2BEPc') and .//span[text()='Начинки']]")
