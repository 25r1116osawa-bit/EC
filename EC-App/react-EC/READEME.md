# ECアプリ（React + Flask）

## 技術構成
- Frontend: React (Vite)
- Backend: Flask

## 機能
- ログイン機能
- 商品一覧
- 





## インストール
npm install styled-components



## CSSの設定（CSS-in-JS）
1. 基本ルール
```
### コンポーネントとスタイルをセットで定義する

```jsx

const Scard = styled.div`
  background-color: #fff;
  padding: 16px;
`;
```

- スタイルはコンポーネント単位で管理する
- グローバルCSSはなるべく使わない
## 2. 命名ルール

### ① 先頭に「S」をつける（推奨）

```jsx
const SCard = styled.div``;
const SButton = styled.button``;
```

👉 「Styled」の略

👉 通常のコンポーネントと区別しやすい

---

### ② PascalCaseで書く（先頭を大文字）

```jsx
const SUserCard = styled.div``;
```

- Reactコンポーネントと同じルール

---

## 3. コンポーネント側の書き方

```jsx
export const Card = (props) => {
  const { children } = props;

  return <SCard>{children}</SCard>;
};
```

- スタイル用コンポーネントを直接使う
- classNameは使わない

---
