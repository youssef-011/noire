# C01 · System map

NOIRÉ is one server-rendered Django application for **one business per local installation**. This map describes the implemented code, not a proposed hosted topology.

```mermaid
flowchart LR
    Browser["Browser<br/>HTML forms and small JavaScript controls"]
    Public["Storefront views<br/>home, search, detail, bag, checkout"]
    Studio["Protected Studio views<br/>catalogue, stock, orders, settings"]
    Auth["Django sessions and CSRF"]
    Catalogue["Catalogue models and queries"]
    Orders["Order services<br/>quote, simulated checkout, transitions"]
    Branding["Branding models and validation"]
    SQLite[("Local SQLite<br/>one database per business")]
    Static["Local static files<br/>CSS, fonts, optional reviewed photographs"]

    Browser -->|Loopback HTTP| Public
    Browser -->|Loopback HTTP| Studio
    Browser -->|Local assets| Static
    Studio --> Auth
    Public --> Catalogue
    Public --> Orders
    Studio --> Catalogue
    Studio --> Orders
    Studio --> Branding
    Catalogue --> SQLite
    Orders -->|Atomic write transactions| SQLite
    Branding --> SQLite
    Auth --> SQLite
```

## Request and data boundaries

- **Discovery:** `storefront/views.py` queries active catalogue records, applies name/note search and collection/family filters, and paginates eight products per page. Product detail selects an available variant. Imported photographs are checked against local integrity indexes before display; missing assets fall back gracefully.
- **Guest commerce:** `storefront/commerce.py` handles browser forms and sessions. `commerce/orders/services.py` owns server-authoritative quote calculation, signed review comparison, idempotent simulated submissions, conditional stock debit, order snapshots, and stock history. Checkout does not contact a payment processor.
- **Administration:** `studio/views.py` and forms require an active permitted administrator for every protected route. `commerce/operations.py` owns inventory adjustments and allowed order transitions; cancellation restores recorded sale debits once. Settings forms validate branding and business values before persistence.
- **Persistence:** `commerce/catalogue`, `commerce/orders`, and `commerce/branding` share one SQLite database. SQLite IMMEDIATE transactions serialize writes in the supported single-process local topology. A separate database is needed for each independently operated business; there is no tenant selector or shared multi-business database.
- **Presentation:** Django templates and local CSS provide the core pages. Small JavaScript files enhance filters, checkout and Studio interactions. C04 includes owner-authorized photographic derivatives; font binaries remain local prerequisites. Missing photographs retain their existing fallback behavior.

The [architecture decision](A01_ARCHITECTURE.md) explains the original tradeoffs. [Q02](../qa/Q02_FINAL_ACCEPTANCE.md) records what was actually tested and what remains open before a public deployment.

## Database relationships

```mermaid
erDiagram
    Collection ||--o{ Product : contains
    Product ||--o{ Variant : offers
    Cart ||--o{ CartLine : contains
    Variant ||--o{ CartLine : selected
    Cart ||--o{ Order : produces
    Order ||--|{ OrderLine : snapshots
    Variant ||--o{ OrderLine : references
    Order ||--o| DemoDelivery : destination
    Cart ||--o{ CheckoutAttempt : retries
    Order o|--o| CheckoutAttempt : result
    Order ||--o{ OrderTransition : history
    User o|--o{ OrderTransition : actor
    Variant ||--o{ StockAdjustment : ledger
    OrderLine o|--o{ StockAdjustment : sale_or_return
    User o|--o{ StockAdjustment : operator
```

## Customer journey

```mermaid
flowchart LR
    Browse[Browse and filter] --> Detail[Choose size]
    Detail --> Bag[Guest bag]
    Bag --> Quote[Signed server-priced review]
    Quote --> Sim[Simulated payment]
    Sim -->|Decline| Bag
    Sim -->|Approve with stock| Receipt[Session-bound confirmation]
    Sim -->|Stale prices or stock| Quote
    Receipt --> Studio[Studio operations]
```

## Order lifecycle

```mermaid
stateDiagram-v2
    [*] --> Confirmed: Successful checkout
    Confirmed --> Processing
    Processing --> Shipped
    Shipped --> Delivered
    Confirmed --> Cancelled
    Processing --> Cancelled
    Pending --> Cancelled
    Delivered --> [*]
    Cancelled --> [*]
```

Checkout creates Confirmed orders directly. Pending can only be cancelled through Studio. Declined attempts create no orders. Cancellation restores recorded stock debits exactly once. Shipped orders cannot be cancelled. StoreConfig is a standalone singleton. Django authentication tables are omitted except for operator references.
