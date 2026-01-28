# Courier Core Addon - Qwen Context

## Project Overview

The `courier_core` is an Odoo addon designed to manage courier incidents for BeraniExpress. It provides an incident logging system that allows tracking of various types of courier-related issues with proper workflow management.

### Key Features:
- Incident logging with title, customer, shipment reference, type, severity, and timestamps
- State-based workflow (Draft → Follow-up → Done)
- Validation to prevent duplicate incidents
- Action buttons to transition between states
- Visual indicators for different incident statuses

## Architecture

### Models
- `courier.incident` - Main model for tracking courier incidents

### Views
- Tree view for listing incidents with color-coded status indicators
- Form view with state management buttons and detailed information

### Security
- Basic access rights defined in CSV file for users in the base group

## Model Fields

### Core Information
- `name` (Char) - Incident title ("Judul Insiden") - Required
- `customer_id` (Many2one) - Customer reference to res.partner - Required
- `shipment_id` (Many2one) - Shipment reference (currently using res.partner) - Optional

### Classification
- `incident_type` (Selection) - Type of incident: health, lost_item, delay, other
- `severity` (Selection) - Urgency level: low, medium, high
- `incident_datetime` (Datetime) - Time of incident - Required, defaults to now

### Status Management
- `state` (Selection) - Workflow status: draft, followup, done - Default: draft
- `resolved_at` (Datetime) - Timestamp when resolved (readonly)

### Descriptive Fields
- `description` (Text) - Incident chronology ("Kronologi")
- `followup_note` (Text) - Follow-up notes ("Catatan")

## Business Logic

### State Transitions
1. Draft → Follow-up: Using `action_mark_followup()` method
2. Follow-up → Done: Using `action_resolve()` method (requires followup_note)

### Constraints
- Unique combination of customer, incident type, and datetime
- Follow-up note required before resolving an incident
- Validation on state change to ensure followup_note exists when status is 'done'

### Methods
- `action_mark_followup()` - Changes state to 'followup'
- `action_resolve()` - Changes state to 'done', sets resolved_at timestamp, validates followup_note exists

## Technical Details

### Dependencies
- Depends on 'base' module only

### Views Configuration
- Tree view with decoration-warning for 'followup' state and decoration-success for 'done' state
- Form view with header buttons for state transitions
- Status bar widget for visual state indication

### Menu Structure
- Root menu: "Courier"
- Sub-menu: "Log Insiden" with tree and form view access

## Development Conventions

### Naming Convention
- Indonesian field labels (e.g., "Judul Insiden", "Pelanggan", "Urgensi")
- English technical names (e.g., `customer_id`, `incident_type`)

### Validation
- Server-side validation using `_check_followup_note_when_done` method
- SQL constraints for uniqueness
- Exception handling with ValidationError

## Building and Running

This is an Odoo addon that follows standard Odoo development patterns:

1. Install the addon in your Odoo instance
2. Update the app list and install "Courier Core - Incident Log"
3. Access the module through the "Courier" menu → "Log Insiden"

### Testing
To test the module functionality:
- Create new incidents through the form view
- Test state transitions (Draft → Follow-up → Done)
- Verify validation rules (duplicate prevention, followup note requirement)

### Customization Points
- Incident types can be extended in the selection field
- Severity levels can be modified
- Additional fields can be added to the model and views
- Workflow states can be expanded if needed

## File Structure
```
courier_core/
├── __init__.py          # Module initialization
├── manifest.py          # Module metadata and dependencies
├── models/
│   └── courier_incident.py  # Main model definition
├── views/
│   └── courier_incident_views.xml  # UI definitions
└── security/
    └── ir.model.access.csv  # Access rights configuration
```

## Common Tasks

When working with this module, typical tasks include:
- Adding new incident types to the selection field
- Modifying the view layouts for better UX
- Extending business logic with additional validation
- Creating reports or analytics based on incident data
- Integrating with other courier management modules