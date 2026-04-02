import styled from "styled-components"

function Header() {
  return (
    <SHeader>
      <Slogo href="/">🏠Simple EC Store</Slogo>
      <Snav>
        <Slink href="">商品一覧</Slink>
        <Slink href="">注文状況</Slink>
        <Slink href="/cart">カート</Slink>
        <Slink href="/login">ログイン</Slink>
      </Snav>
    </SHeader>
  );
}

export default Header


const SHeader = styled.header`
    position: sticky; // ヘッダーの位置を固定
    display:flex;
    justify-content:space-between;
    border-bottom:1px solid #e5e7eb;
    box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
    height:70px;
    align-items:center;
    padding:0 5%;
    background-color:#fff;
`
const Snav = styled.nav`
    display:flex;
    gap:16px; 
    font-weight:bold;
`
const Slogo = styled.a`
    font-weight: bold;
    font-size: 1.3rem;
    color: #1f2937;
    text-decoration: none;
`

const Slink = styled.a`
  color:#69C3A5;
  text-decoration:none;
  font-size:18px;

  &:hover{
    color: #4aa88c;
  }
`
