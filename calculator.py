class ProductCalculator:
    def __init__(self, name, buy_price, sell_price, expenses):
        self.name = name
        self.buy_price = buy_price
        self.sell_price = sell_price
        self.expenses = expenses

    def get_profit(self):
        return self.sell_price - self.buy_price - self.expenses

    def get_report(self):
        profit = self.get_profit()
        text = (
            f"Товар: {self.name}\n"
            f"Цена продажи: {self.sell_price} ₽\n"
            f"Закупка + расходы: {self.buy_price + self.expenses} ₽\n"
            f"Чистая прибыль с 1 штуки: {profit} ₽"
        )
        if profit <= 0:
            text += "\n⚠️ Внимание: товар продаётся в минус!"

        text += "\n\n🎨 Нужна продающая инфографика для этого товара? Пишите: @твой_ник_в_тг"
        return text
