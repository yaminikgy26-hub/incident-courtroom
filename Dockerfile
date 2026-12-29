FROM python:3.12-slim
WORKDIR /app
COPY . .
CMD ["sh","-c","python test_agent.py && python test_level2.py && python level2.py scenarios/*"]
