# ByteBites UML Class Diagram

```mermaid
classDiagram
    class Customer {
        +str name
        +List~Order~ purchase_history
        +add_order(order: Order) None
        +is_real_user() bool
    }

    class MenuItem {
        +str name
        +float price
        +str category
        +float popularity_rating
    }

    class Menu {
        +List~MenuItem~ items
        +add_item(item: MenuItem) None
        +filter_by_category(category: str) List~MenuItem~
    }

    class Order {
        +List~MenuItem~ selected_items
        +add_item(item: MenuItem) None
        +compute_total() float
    }

    Customer "1" *-- "0..*" Order : purchase_history
    Menu "1" o-- "0..*" MenuItem : contains
    Order "1" o-- "1..*" MenuItem : selected_items
```
