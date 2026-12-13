<a id="ch13"></a>

# 13장 이미지, 음성과 그래프의 표현

이미지를 패치로, 음성을 시간 구간으로, 그래프를 노드와 간선으로 나타냅니다. [10장](10-language-models-transformers.md)에서 본 위치 정보가 다른 입력에서는 어떤 역할을 하는지 살펴봅니다.

패치를 평균하면 순서가 사라지고, 음성 구간의 순서를 섞으면 같은 소리도 다른 단어가 될 수 있습니다. 반면 그래프에서는 노드 번호를 바꿔도 같은 연결 관계를 보존할 수 있습니다. 입력을 표현할 때는 어떤 변화를 구별해야 하는지부터 정합니다.

<a id="s13-1"></a>

## 13.1 이미지, 언어와 영상 모델

CLIP과 SigLIP에서 이미지와 문장을 같은 표현 공간에 놓는 방법을 봅니다. 생성 모델에서는 U-Net과 DiT의 구조, 이미지에 시간축을 더할 때 필요한 연산과 프레임 일관성을 비교합니다.

- [Vision과 멀티모달 모델](../tracks/T2-models-training/T2.4-modality-specific-models.md#content-vision-multimodal)
- [CME296 4강 104~108쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture4.pdf#page=104)

<a id="ex13-1"></a>

### 13.1 연습 문제

행은 자전거와 기차 사진, 열은 ‘자전거’와 ‘기차’라는 설명입니다. 유사도 행렬 `[[0.9, 0.2], [0.4, 0.8]]`에서 행별, 열별 최댓값을 찾으세요. ‘자전거’를 ‘탈것’으로 바꿔 첫 열이 `[0.7, 0.85]`가 되면 기존 일대일 정답표를 그대로 써도 될까요?

**관련 실습**　[이미지와 설명의 짝 찾기](../tracks/T2-models-training/T2.4-modality-specific-models.md#lab-image-text)

<a id="s13-2"></a>

## 13.2 이미지 모델의 미세조정

DreamBooth에서 참조 사진 몇 장과 드문 식별 토큰으로 특정 대상을 학습합니다. 프롬프트의 배경을 바꿔도 같은 대상이 나오는지 살펴봅니다.

- [DreamBooth로 이미지 모델 미세조정하기](../tracks/T2-models-training/T2.3-adaptation-alignment.md#dreambooth)
- [CME296 6강 69~71쪽](https://cme296.stanford.edu/slides/spring26-cme296-lecture6.pdf#page=69)

<a id="ex13-2"></a>

### 13.2 연습 문제

참조 사진 속 개가 항상 잔디밭에 있습니다. 대상과 배경을 구별해 학습했는지 확인할 두 프롬프트를 정하세요.

<details>
<summary>풀이</summary>

같은 식별 토큰과 개의 자세를 유지하고 잔디밭과 실내처럼 배경만 바꿉니다. 개의 특징과 배경 반영 여부를 따로 채점합니다.

</details>

<a id="s13-3"></a>

## 13.3 음향 모델과 음성 인식

음향 증거와 언어 모델의 사전확률이 같은 소리를 다른 단어열로 해석하는 과정에 어떻게 쓰이는지 봅니다.

**더 읽기**　[음향 모델과 음성 인식](../tracks/T2-models-training/T2.4-modality-specific-models.md#speech-decoding)

<a id="ex13-3"></a>

### 13.3 연습 문제

후보 A의 음향 가능도와 사전확률은 0.8과 0.2, B는 0.5와 0.6입니다. 두 값을 곱해 순위를 정하세요.

<details>
<summary>풀이</summary>

A는 0.16, B는 0.30입니다. 음향 가능도는 A가 높지만 곱을 기준으로 하면 B가 앞섭니다.

</details>

<a id="s13-4"></a>

## 13.4 그래프 신경망의 메시지 전달

이웃의 특성을 모아 노드 표현을 갱신하고 한 층이 볼 수 있는 범위를 확인합니다.

**더 읽기**　[그래프 신경망의 메시지 전달](../tracks/T2-models-training/T2.4-modality-specific-models.md#graph-message-passing)

<a id="ex13-4"></a>

### 13.4 연습 문제

A와 B, B와 C만 연결돼 있습니다. 각 층에서 바로 이웃의 값만 받는다면 C의 초기 정보는 몇 층 뒤 A에 도달할 수 있을까요?

<details>
<summary>풀이</summary>

두 층이 필요합니다. 첫 층에서 B가 C의 정보를 받고 다음 층에서 A가 B로부터 받습니다.

</details>

<a id="q13"></a>

## 13장 확인 문제

흰색 패치와 검은색 패치의 수는 같고 위치만 다른 두 이미지를 패치 벡터의 평균으로 표현했습니다. 두 이미지가 구분될 조건을 설명하세요.

<details>
<summary>풀이</summary>

각 패치가 색만 나타내면 순서를 바꿔도 평균은 같습니다. 위치별로 벡터를 따로 유지하거나 색과 위치의 결합을 반영해야 합니다. 위치 벡터를 단순히 더한 뒤 평균을 내도 두 합은 같습니다.

</details>
