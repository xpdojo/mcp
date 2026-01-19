from pathlib import Path

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("local-file-search")


@mcp.tool()
def find_files(
    keyword: str,
    base_path: str = ".",
) -> list[str]:
    """
    지정한 키워드를 파일 이름에 포함한 파일 목록을 반환합니다.
    """
    base_dir = Path(base_path).expanduser()
    results = []
    for path in base_dir.rglob("*"):
        if path.is_file() and keyword.lower() in path.name.lower():
            results.append(str(path))
    return results


if __name__ == "__main__":
    mcp.run()
