# Object Complexity Classification

## Purpose

Complexity classification helps plan migration in safe batches and prevents difficult objects from being treated as automatic conversions.

Every discovered object must receive level 1, 2, or 3.

## Level 1: Straightforward

Definition:

- Object can likely be converted with deterministic rules and light review.

Typical examples:

- Table with common data types.
- Primary key and simple foreign keys.
- Simple default constraints.
- Simple unique indexes.
- Simple view with joins, filters, and basic aggregation.
- Simple scalar function with direct PostgreSQL equivalents.

Signals:

- No dynamic SQL.
- No temp table pipeline.
- No cursor.
- No cross-database reference.
- No SQL Server-specific locking hints that affect correctness.
- Minimal procedural logic.

Expected workflow:

- Convert early.
- Review normally.
- Apply to sandbox after confirmation.
- Validate syntax and dependencies.

## Level 2: Moderate

Definition:

- Object can likely be converted but requires focused review and possible iterative fixes.

Typical examples:

- View with complex expressions or date logic.
- Procedure with branching but no dynamic SQL.
- Function using SQL Server built-ins needing translation.
- Table with computed columns.
- Filtered indexes.
- Trigger with simple single-row assumptions that need verification.

Signals:

- Multiple SQL Server-specific functions.
- Temporary objects with limited scope.
- Moderate procedural logic.
- Output parameters.
- Error handling.
- Non-trivial dependency ordering.

Expected workflow:

- Convert after level 1 dependencies.
- Require Reviewer Agent findings.
- Validate in sandbox.
- Capture lessons from fixes.

## Level 3: Complex Or Redesign Required

Definition:

- Object requires manual design decisions, behavioral review, or decomposition.

Typical examples:

- Large stored procedure with dynamic SQL.
- Cursor-heavy procedure.
- Procedure orchestrating multiple business steps.
- Trigger relying on SQL Server multi-row pseudo-table behavior.
- Cross-database or linked-server logic.
- Complex transaction handling.
- Objects tightly coupled to SQL Server-specific features.

Signals:

- Dynamic SQL.
- Cursors.
- Linked server.
- Cross-database references.
- `MERGE` with complex behavior.
- `TRY...CATCH` with transaction state logic.
- `RAISERROR`/`THROW` behavior that affects application flow.
- Temp table pipelines across many steps.
- SQL Server Agent/job assumptions.

Expected workflow:

- Do not treat as automatic.
- Produce analysis and redesign notes first.
- Require human migration strategy.
- Convert only after strategy approval.
- Mark report as requiring manual review.

## Classification Output

Each object classification should include:

```json
{
  "object_id": "dbo.usp_UpdateOrder",
  "object_type": "procedure",
  "complexity_level": 3,
  "risk_tags": ["dynamic_sql", "transaction_handling"],
  "reasons": [
    "Uses EXEC with generated SQL",
    "Contains TRY/CATCH with transaction rollback"
  ],
  "recommended_next_step": "manual_design_review"
}
```

## Classification Rules

- When uncertain between two levels, choose the higher level.
- A level 3 dependency can raise the planning risk of dependent objects.
- Classification must be stored and reviewable.
- Classification can be updated after validation evidence.

