class GooglePage:
    def __init__(self, driver):
        self.driver = driver
        self.url = "http://tatweer.fortiddns.com:41341/#/account/login"

    def open(self):
        self.driver.get(self.url)

    def get_title(self):
        return self.driver.title
