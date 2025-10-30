class Product:
    name: str
    price: int
    stock: int

    def __init__(self, name: str, price: int, stock: int):
        self.name = name
        self.price = price
        self.stock = stock

    def update_stock(self, quantity: int) -> None:
        """
        Обновление товара на складе. Если хотите увеличить количество товара, то передайте
        положительный quantity, иначе - отрицательный.

        :param quantity:
        :return:
        """
        tmp = self.stock + quantity
        if tmp < 0:
            raise Exception('Количество товара не может быть отрицательным')
        self.stock = tmp

    def __str__(self) -> str:
        return f'{self.name} {self.price} ₽/шт. [{self.stock} шт.]'


class Order:
    products: dict[Product, int]

    def __init__(self):
        self.products = dict()

    def add_product(self, product: Product, quantity: int) -> None:
        product.update_stock(-quantity)
        if product not in self.products:
            self.products[product] = 0
        self.products[product] += quantity

    def calculate_total(self) -> int:
        total_sum = 0
        for product, quantity in self.products.items():
            total_sum += product.price * quantity
        return total_sum


class Store:
    products: list[Product]

    def __init__(self):
        self.products = []

    def add_product(self, product: Product) -> None:
        self.products.append(product)

    def list_products(self) -> None:
        for p in self.products:
            print(p)

    @staticmethod
    def create_order() -> Order:
        return Order()


if __name__ == "__main__":
    # Создаем магазин
    store = Store()

    # Создаем товары
    product1 = Product("Ноутбук", 1000, 5)
    product2 = Product("Смартфон", 500, 10)

    # Добавляем товары в магазин
    store.add_product(product1)
    store.add_product(product2)

    # Список всех товаров
    store.list_products()

    # Создаем заказ
    order = store.create_order()

    # Добавляем товары в заказ
    order.add_product(product1, 2)
    order.add_product(product2, 3)

    # Выводим общую стоимость заказа
    total = order.calculate_total()
    print(f"Общая стоимость заказа: {total}")

    # Проверяем остатки на складе после заказа
    store.list_products()
