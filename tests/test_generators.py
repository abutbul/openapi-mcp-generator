from openapi_mcp_generator.generators import generate_tool_definitions


def test_optional_primitive_parameters_default_to_none():
    spec = {
        "paths": {
            "/search": {
                "get": {
                    "operationId": "search",
                    "parameters": [
                        {
                            "name": "query",
                            "in": "query",
                            "required": True,
                            "schema": {"type": "string"},
                        },
                        {"name": "cursor", "in": "query", "schema": {"type": "string"}},
                        {"name": "limit", "in": "query", "schema": {"type": "integer"}},
                        {"name": "score", "in": "query", "schema": {"type": "number"}},
                        {"name": "verified", "in": "query", "schema": {"type": "boolean"}},
                    ],
                }
            }
        }
    }

    definitions = generate_tool_definitions(spec)

    assert (
        "async def search(query: str, ctx: Context, cursor: Optional[str] = None, "
        "limit: Optional[int] = None, score: Optional[float] = None, "
        "verified: Optional[bool] = None) -> str:"
    ) in definitions
    assert "if cursor is not None:" in definitions
    assert "if limit is not None:" in definitions
    assert "if score is not None:" in definitions
    assert "if verified is not None:" in definitions
    compile(definitions, "<generated-tools>", "exec")
