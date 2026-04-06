import styled from "styled-components"

function ProductCard() {
    return (
        <>
            <SContainer> {/*div*/}
                <div>
                <a href="">
                    <CardImage>
                        <img src="https://picsum.photos/300/200" alt="商品" />
                        <Overlay>
                            <p>商品名</p>
                            <p>￥11,000円</p>
                        </Overlay>
                    </CardImage>
                </a>
                </div>
            </SContainer>
        </>
    );
}

export default ProductCard


const SContainer = styled.div`
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
    gap: 24px;
    padding: 40px 20px;
    width: 90%;
    margin: 0 auto;
    background-color: #ffffff;
    border-radius: 16px;
    border: 1px solid #b5a28a;
`


const CardImage = styled.div`
  position: relative;
  overflow: hidden;
  border-radius: 12px;

  img {
    width: 100%;
    height: 200px;
    object-fit: cover;
    display: block;
  }
`;

// 画像に文字を重ねる
const Overlay = styled.div`
  position: absolute;
  bottom: 0;
  left: 0;
  width: 100%;

  padding: 10px;
  background: rgba(0, 0, 0, 0.5); /* 半透明 */
  color: white;

  p {
    margin: 0;
  }
`;
