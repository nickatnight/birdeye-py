# ADR-0001: Follow the Birdeye Data API docs without breaking existing calls

## Status

Accepted

## Date

2026-12-07

## Context

birdeyepy has 41 methods. Birdeye's [Data API OpenAPI spec](https://data.birdeye.so/docs/openapi/data/openapi_docs.json) lists 100 endpoints. Compared with the spec:

- 3 methods send a param name the spec does not list.
- About 25 methods are missing optional params the spec documents.
- 3 methods call endpoints the spec marks `deprecated`.
- 4 methods call endpoints the spec no longer lists.
- 64 endpoints have no method.

The work ships as a series of small patch releases. This ADR sets the rules every one of them follows when a method builds a request.

## Decision

- **New params** are keyword-only, `Optional[...] = None`, and left out of the request when `None`. The server's default then applies, and existing calls send the same request as before.
- **Required API params** are required keyword-only Python args, unless the client already gives that param a default.
- **Booleans and lists** go through `@as_api_args`, which sends `True` as `"true"` and joins a list with commas. A POST body field that the spec types as `array` is sent as a JSON list.
- **POST endpoints** send each field where the spec puts it: body fields as `json=`, query fields as `params=`. `BirdEyeRequestParams` has a `json` key for this.
- **Names** match the API, except that `type` becomes `type_in_time`, and params named after Python keywords (`from`, `to`) get a `_time` or `_value` suffix, whichever matches the param's meaning in the docs.
- **Allowed values** are not validated on the client. They are listed in the docstring, and the server returns 400 for a bad value.
- **Responses** are returned as `dict`, unchanged.
- **Deprecated endpoints** keep their method and get a `.. deprecated::` docstring note. There is no runtime `DeprecationWarning`.
- **Endpoints the spec no longer lists** keep their method and get a docstring note saying they may stop working.

Signatures never change. A fix that only changes which key the client sends still ships as a patch release. After such a fix, the server reads a value it used to ignore, so a caller who passed a bad value can start getting server errors.

## Alternatives considered

### Remove the methods for undocumented endpoints
- Pros: the client only covers what Birdeye documents.
- Cons: callers that still get answers from those endpoints break.
- Rejected: removal is a breaking change. It can come later, in a release that says so.

### Raise a runtime `DeprecationWarning` on deprecated methods
- Pros: callers notice without reading the docs.
- Cons: the replacement methods do not exist yet, so the warning would have nothing to point to.
- Rejected for now: revisit once the client wraps the replacement endpoints.

### Validate enum values on the client
- Pros: a bad value fails before a network call.
- Cons: Birdeye adds values over time, so the client's copy would go stale and reject valid input.
- Rejected: the server already returns 400.

### Typed response models
- Pros: autocompletion and type checking on response fields.
- Cons: about 100 response schemas to model and keep in sync.
- Rejected: out of scope. Responses stay `dict`.

## Consequences

- Upgrading inside this series does not change any request a caller already makes, except for the documented param-name fixes.
- Callers learn about deprecations from the docs, not at runtime.
- An invalid enum value costs a round trip and comes back as `BirdEyeRequestError`.
- `RequestsClient.send` must keep forwarding extra kwargs to `requests`. `tests/unit/utils/test_http.py` checks that `json=` and `params=` both reach it.
