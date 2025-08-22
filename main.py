from fastmcp import FastMCP
import yfinance as yf

mcp = FastMCP(name='yfinance MCP Server')


@mcp.tool
def get_current_stock_price(ticker: str) -> float:
    """
    Retorna valor atual de uma ação com base no código da empresa
    """
    data = yf.Ticker(ticker)
    return data.fast_info.get('lastPrice')

@mcp.tool
def get_history_stock_price(ticker: str, period: str) -> dict:
    """
    Retorna historico de valor de uma ação com base no código da empresa e no período,
    period: str
        | valid periods: 1d,5d,1mo,3mo,6mo,1y,2y,5y,10y,ytd,max
        | default: 1mo
        | can combine with stard/end e.g. end = start + period
    """
    data = yf.Ticker(ticker)
    return data.history(period=period).to_dict()

@mcp.tool
def get_company_info(ticker: str) -> dict:
    """
    Retorna dados completos da empresa.
    com base no código da empresa.
    """
    data = yf.Ticker(ticker)
    return data.info


if __name__ == "__main__":
    # transport stdio
    ## fastmcp run main.py
    # transport http
    ## fastmcp run main.py --transport http --host 127.0.0.1 --port 8001
    mcp.run()