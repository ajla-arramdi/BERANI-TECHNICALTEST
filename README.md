# Courier Core - Incident Log System

Modul Odoo 18 untuk manajemen insiden kurir BeraniExpress.

## Fitur

- **Log Insiden**: Pencatatan dan pengelolaan insiden pengiriman
- **Manajemen Pelanggan**: Data pelanggan kurir
- **Manajemen Pengiriman**: Tracking nomor resi dan status pengiriman

## Instalasi

1. Copy folder `courier_core` ke direktori `addons` Odoo
2. Restart Odoo server
3. Aktifkan mode developer
4. Update Apps List (Apps > Update Apps List)
5. Cari "Courier Core" dan klik Install

## Manual Test Steps

### 1. Membuat Data Pelanggan
1. Buka menu **Courier > Pelanggan**
2. Klik **New**
3. Isi nama pelanggan (wajib), email, phone, dan address
4. Klik **Save**

### 2. Membuat Data Pengiriman
1. Buka menu **Courier > Pengiriman**
2. Klik **New**
3. Isi tracking number (wajib) dan pilih customer
4. Isi origin, destination, weight, dan tanggal pengiriman
5. Klik **Save**

### 3. Membuat Log Insiden
1. Buka menu **Courier > Log Insiden**
2. Klik **New**
3. Isi data insiden:
   - **Judul Insiden** (wajib)
   - **Pelanggan** (wajib)
   - **No. Resi** (opsional)
   - **Tipe** (health, lost_item, delay, other)
   - **Urgensi** (low, medium, high)
   - **Waktu** (default: sekarang)
   - **Kronologi** (deskripsi insiden)
4. Klik **Save**

### 4. Workflow Status Insiden
1. **Draft → Follow-up**: Klik tombol "Mark Follow-up"
2. **Follow-up → Done**:
   - Isi **Catatan** follow-up (wajib)
   - Klik tombol "Resolve"
   - Field "Selesai pada" akan terisi otomatis

### 5. Validasi yang Diterapkan

#### SQL Constraint
- Tidak boleh ada duplikat insiden dengan kombinasi yang sama: customer + tipe + waktu

#### Python Constraint
- Catatan follow-up wajib diisi sebelum insiden bisa di-resolve

### 6. UI Decorations
- Baris dengan status **Follow-up**: warna kuning (warning)
- Baris dengan status **Done**: warna hijau (success)

## Struktur Modul

```
courier_core/
├── __init__.py
├── __manifest__.py
├── models/
│   ├── __init__.py
│   ├── courier_customer.py
│   ├── courier_incident.py
│   └── courier_shipment.py
├── security/
│   └── ir.model.access.csv
└── views/
    ├── courier_customer_views.xml
    ├── courier_incident_views.xml
    └── courier_shipment_views.xml
```

## Data Model

### courier.incident
| Field | Type | Description |
|-------|------|-------------|
| name | Char | Judul Insiden (required) |
| customer_id | Many2one | Pelanggan (required) |
| shipment_id | Many2one | No. Resi |
| incident_type | Selection | Tipe (health, lost_item, delay, other) |
| incident_datetime | Datetime | Waktu (required, default: now) |
| severity | Selection | Urgensi (low, medium, high) |
| description | Text | Kronologi |
| followup_note | Text | Catatan |
| state | Selection | Status (draft, followup, done) |
| resolved_at | Datetime | Selesai pada (readonly) |

### courier.customer
| Field | Type | Description |
|-------|------|-------------|
| name | Char | Customer Name (required) |
| email | Char | Email |
| phone | Char | Phone |
| address | Text | Address |
| is_active | Boolean | Active (default: True) |

### courier.shipment
| Field | Type | Description |
|-------|------|-------------|
| tracking_number | Char | Tracking Number (required) |
| customer_id | Many2one | Customer (required) |
| origin | Char | Origin |
| destination | Char | Destination |
| weight | Float | Weight (kg) |
| shipping_date | Date | Shipping Date |
| estimated_delivery | Date | Estimated Delivery |
| status | Selection | Status (pending, in_transit, delivered, returned) |
| notes | Text | Notes |

## License

LGPL-3
