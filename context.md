# Context: Chinook Data


## Overview
Relational data modeled (SQLite) after a digital media store. Includes tables for artists, albums, media tracks, invoices and customers.


## Tables

### albums
**Purpose:** Information of all the albums present in the media store
**Grain:** one row per album
**Primary key:** AlbumId

| Column | Description  | Type |
|---|---|---|
| AlbumId | Unique identifier for each album | INTEGER |
| Title | Album title | NVARCHAR(160) |
| ArtistId | Artist Id of the artist performing in the album | INTEGER |

### artists

**Purpose:** Information of all the artists with albums in the media store
**Grain:** one row per artist
**Primary key:** ArtistId

| Column | Description | Type |
|---|---|---|
| ArtistId | Unique identifier for each artist | INTEGER |
| Name | Artist name | NVARCHAR(120) |

### genres

**Purpose:** Information of all genres
**Grain:** one row per genre
**Primary key:** GenreId

| Column | Description | Type |
|---|---|---|
| GenreId | Unique identifier for each genre | INTEGER |
| Name | Genre value | NVARCHAR(120) |

### media_types

**Purpose:** Information of all media types
**Grain:** one row per media_type
**Primary key:** MediaTypeId

| Column | Description | Type |
|---|---|---|
| MediaTypeId | Unique identifier for each media type | INTEGER |
| Name | Media type value (MPEG, AAC etc) | NVARCHAR(120) |

### playlists

**Purpose:** Information of all playlists on the platform
**Grain:** one row per playlist
**Primary key:** PlaylistId

| Column | Description | Type |
|---|---|---|
| PlaylistId | Unique identifier for each playlist | INTEGER |
| Name | Playlist name | NVARCHAR(120) |

### playlist_track

**Purpose:** mapping of which all tracks exist in which all playlists
**Grain:** One row per track per playlist
**Primary key:** PlaylistId, TrackId

| Column | Description | Type |
|---|---|---|
| PlaylistId | Identifier for each playlist | INTEGER |
| TrackId | Identifier for each track | INTEGER |

### tracks

**Purpose:** Information of all tracks listed on the platform
**Grain:** One row per track
**Primary key:** TrackId

| Column | Description | Type |
|---|---|---|
| TrackId | Unique identifier for each track | INTEGER |
| Name | Name of the track | NVARCHAR(200) |
| AlbumId | Identifier for album the track is part of | INTEGER |
| MediaTypeId | Identifier of media type of the track | INTEGER |
| GenreId | Identifier of genre of the track | INTEGER |
| Composer | Name of composer of the track | NVARCHAR(220) |
| Milliseconds | Duration of track in milliseconds | INTEGER |
| Bytes | Size of track in bytes | INTEGER |
| UnitPrice | Value credited (stored as a positive number) | NUMERIC |

### invoice_items

**Purpose:** Information of which all tracks were sold in which all invoices
**Grain:** One row per inovice per track
**Primary key:** InvoiceItemId

| Column | Description | Type |
|---|---|---|
| InvoiceItemId | Unique identier for each invoice-track pair | INTEGER |
| InvoiceId | Identifier for the invoice | INTEGER |
| TrackId | Identifier for the track | INTEGER |
| UnitPrice | Price per track (same as UnitPrice in tracks) | NUMERIC |
| Quantity | Quantity bought | INTEGER |

### invoices

**Purpose:** Information of all the invoices
**Grain:** One row per invoice
**Primary key:** InvoiceId

| Column | Description | Type |
|---|---|---|
| InvoiceId | Unique identifier for each invoice | INTEGER |
| CustomerId | Identifier for the customer for that invoice | INTEGER |
| InvoiceDate | Date of purchase | DATETIME |
| BillingAddress | Billing Address | NVARCHAR(70) |
| BillingCity | Billing City | NVARCHAR(40) |
| BillingState | Billing State | NVARCHAR(40) |
| BillingCountry | Billing Country | NVARCHAR(40) |
| BillingPostalCode | Billing Postal Code | NVARCHAR(40) |
| Total | Total purchase price of that invoice | NUMERIC |

### customers

**Purpose:** Information of all the customers
**Grain:** One row per customer
**Primary key:** CustomerId

| Column | Description | Type |
|---|---|---|
| CustomerId | Unique identifier for each customer | INTEGER |
| FirstName | First name of the customer | NVARCHAR(40) |
| LastName | Last name of the customer | NVARCHAR(20) |
| Company | Company for which the Customer works | NVARCHAR(80) |
| Address | Address of the customer | NVARCHAR(70) |
| City | City where the customer lives | NVARCHAR(40) |
| State | State where the customer lives | NVARCHAR(40) |
| Country | Country where the customer lives | NVARCHAR(40) |
| PostalCode | Postal code of the customer | NVARCHAR(10) |
| Phone | Phone number of the customer | NVARCHAR(24) |
| Fax | Fax number of the customer | NVARCHAR(24) |
| Email | Email id of the customer | NVARCHAR(60) |
| SupportRepId | Employee id who supports the customer | INTEGER |

### employees

**Purpose:** Information of all the employees
**Grain:** One row per employee
**Primary key:** EmployeeId

| Column | Description | Type |
|---|---|---|
| EmployeeId | Unique identifier for each employee | INTEGER |
| LastName | Last name of the employee | NVARCHAR(20) |
| FirstName | First name of the employee | NVARCHAR(20) |
| Title | Designation of the employee | NVARCHAR(30) |
| ReportsTo | EmployeeId of the manager | INTEGER |
| BirthDate | Birth date of the employee | DATET IME |
| HireDate | The date the employee was hired on | DATETIME |
| Address | Address of the employee | NVARCHAR(70) |
| City | City where the employee lives | NVARCHAR(40) |
| State | State where the employee lives | NVARCHAR(40) |
| Country | Country where the employee lives | NVARCHAR(40) |
| PostalCode | Postal code of the employee | NVARCHAR(10) |
| Phone | Phone number of the employee | NVARCHAR(24) |
| Fax | Fax number of the employee | NVARCHAR(24) |
| Email | Email id of the employee | NVARCHAR(60) |


## Relationships
- tracks.MediaTypeId = media_types.MediaTypeId (zero-or-many to one relationship)
- tracks.GenreId = genres.GenreId (zero-or-many to one relationship)
- tracks.AlbumId = albums.AlbumId (zero-or-many to one relationship)
- albums.ArtistId = artists.ArtistId (zero-or-many to one relationship)
- playlist_track.PlaylistId = playlists.PlaylistId (zero-or-many to one relationship)
- playlist_track.TrackId = tracks.TrackId (zero-or-many to one relationship)
- invoice_items.TrackId = tracks.TrackId (zero-or-many to one relationship)
- invoice_items.InvoiceId = invoices.InvoiceId (many to one relationship)
- invoices.CustomerId = customers.CustomerId (zero-or-many to one relationship)
- customers.SupportRepId = employees.EmployeeId (zero-or-many to one relationship)