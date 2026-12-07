# Simple LLM Gateway Proxy

This Python script acts as a basic LLM Gateway, proxying requests to an actual LLM API. It demonstrates the concept of an intermediary layer that can manage, route, and potentially transform requests and responses between applications and various LLM models.

## Language

`python`

## How to Run

1. Set LLM_API_URL and LLM_API_KEY environment variables to your LLM provider's endpoint and key.
2. Run the script: python llm_gateway.py
3. Send POST requests to http://localhost:8000 with a JSON body compatible with your LLM API.

## Original Article

This example accompanies the Turkish article: [LLM Gateway ve Yapay Zeka Kontrol Paneli: Uygulamalar ve Modeller Arasındaki Katman](https://fatihsoysal.com/blog/llm-gateway-ve-yapay-zeka-kontrol-paneli-uygulamalar-ve-modeller-arasindaki-katman/).

## License

MIT — see [LICENSE](LICENSE).
