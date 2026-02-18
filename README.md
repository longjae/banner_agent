# Product Image Generation Agent: BannerAgency Implementation

이 프로젝트는 **[BannerAgency: Advertising Banner Design with Multimodal LLM Agents](https://www.alphaxiv.org/abs/2503.11060?chatId=019c661b-617a-7ee9-8e6b-98edfe6dee29)** 논문의 개념을 바탕으로 구현된 AI 에이전트입니다.

Multimodal LLM (Gemini 2.5 Flash)과 LangGraph를 활용하여 광고 배너 제작의 전체 워크플로우(기획, 디자인, 검토)를 자동화하는 시스템입니다.

## 🚀 주요 기능 (Features)

이 에이전트는 전문 디자이너 팀처럼 협업하는 여러 모듈로 구성되어 있습니다:

- **Strategist (전략가)**: 사용자의 요청을 분석하고 효과적인 광고 전략이 담긴 크리에이티브 브리프를 작성합니다.
- **Background Designer (배경 디자이너)**: 브리프 내용을 바탕으로 최적의 배경 이미지를 생성합니다.
- **Foreground Designer (전경 디자이너)**: 텍스트, 로고, 상품 이미지 등의 배치와 스타일을 결정하는 레이아웃 청사진(Layout Blueprint)을 생성합니다.
- **Reviewer (검토자)**: 생성된 결과물을 디자인 원칙에 따라 평가하고 피드백을 제공하여 품질을 개선합니다. (최대 3회 반복 개선)

## 🛠️ 설치 방법 (Installation)

이 프로젝트는 [uv](https://github.com/astral-sh/uv)를 사용하여 패키지를 관리합니다.

### 1. 저장소 클론 (Clone Repository)

```bash
git clone https://github.com/USERNAME/product_image_generation_agent.git
cd product_image_generation_agent
```

### 2. 의존성 설치 (Install Dependencies)

```bash
uv sync
```

### 3. 환경 변수 설정 (Configuration)

Google Cloud Platform (GCP) 사용을 위한 설정이 필요합니다.

## 🏃 실행 방법 (Usage)

FastAPI 서버를 실행하여 에이전트를 시작합니다.

```bash
uv run main.py
```

또는 직접 `uvicorn`을 사용할 수 있습니다:

```bash
uv run uvicorn main:app --reload
```

## 📖 API 문서 (API Documentation)

서버가 실행된 후 브라우저에서 `http://localhost:8000/docs`로 접속하면 Swagger UI를 통해 API를 테스트할 수 있습니다.

### 배너 생성 (Generate Banner)

- **Endpoint**: `POST /banner`
- **Body**:
  ```json
  {
    "prompt": "여름 맞이 시원한 아이스 커피 프로모션 배너",
    "width": 1024,
    "height": 1024
  }
  ```

## 📚 참고 문헌 (References)

- **Paper**: [BannerAgency: Advertising Banner Design with Multimodal LLM Agents](https://www.alphaxiv.org/abs/2503.11060?chatId=019c661b-617a-7ee9-8e6b-98edfe6dee29) - alphaXiv

