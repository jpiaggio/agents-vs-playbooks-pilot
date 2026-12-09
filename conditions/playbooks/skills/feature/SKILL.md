---
name: feature
description: "Workflow for adding new public API to this library from a spec: contract-first, consistent with sibling methods, Javadoc and tests. Use for feature requests and new methods."
---
# Feature playbook

1. **Turn the spec into a checklist** of behaviours, including null, empty, invalid-argument
   and boundary cases. Every bullet in the request becomes at least one assertion.
2. **Study 2-3 sibling methods** in the same class (naming, null handling, exceptions, Javadoc
   style, overload sets for primitives) and mirror them.
3. **Write the tests first** in the matching test class (or a new `<Class><Feature>Test`).
4. **Implement**: Java 8 only, `final` params/locals, Javadoc with `@param/@return/@throws`
   and `@since 3.19.0`.
5. **Verify** the new tests plus the existing test class(es) for the touched class.
6. Re-read the request and tick every bullet before finishing.
