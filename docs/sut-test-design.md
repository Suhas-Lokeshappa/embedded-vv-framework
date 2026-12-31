# System Under Test - Test Design Specification

## 1. Test Design Approach

State transition testing is applied to verify
valid and invalid controller behavior.

## 2. Test Cases

| Test ID | Requirement ID | Initial State | Event | Expected State | Expected Result |
|---|---|---|---|---|---|
| TC-SUT-001 | SUT-FR-001 | Uninitialized | Initialize | IDLE | Success |
| TC-SUT-002 | SUT-FR-002 | IDLE | START | RUNNING | Accepted |
| TC-SUT-003 | SUT-FR-003 | RUNNING | STOP | IDLE | Accepted |
| TC-SUT-004 | SUT-FR-004 | RUNNING | INJECT_FAULT | FAULT | Accepted |
| TC-SUT-005 | SUT-FR-005 | FAULT | RESET | IDLE | Accepted |
| TC-SUT-006 | SUT-FR-006 | IDLE | STOP | IDLE | Rejected |
| TC-SUT-007 | SUT-FR-006 | IDLE | INJECT_FAULT | IDLE | Rejected |
| TC-SUT-008 | SUT-FR-006 | IDLE | RESET | IDLE | Rejected |
| TC-SUT-009 | SUT-FR-006 | RUNNING | START | RUNNING | Rejected |
| TC-SUT-010 | SUT-FR-006 | RUNNING | RESET | RUNNING | Rejected |
| TC-SUT-011 | SUT-FR-006 | FAULT | START | FAULT | Rejected |
| TC-SUT-012 | SUT-FR-006 | FAULT | STOP | FAULT | Rejected |
| TC-SUT-013 | SUT-FR-006 | FAULT | INJECT_FAULT | FAULT | Rejected |

## 3. Coverage

- SUT requirements: 6
- Defined state-event combinations: 12
- Valid transition test cases: 4
- Invalid transition test cases: 8
- Initialization test cases: 1
- Total designed test cases: 13

## 4. Test Preconditions

Each test shall begin with a fresh controller
instance and establish the required initial state
using supported controller operations.

## 5. Execution Status

Test cases designed. Implementation and execution
are pending.