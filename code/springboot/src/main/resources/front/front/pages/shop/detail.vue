<template>
	<view class="detail-container" v-if="product">
		<!-- 商品图片 -->
		<swiper class="product-swiper" indicator-dots autoplay circular>
			<swiper-item>
				<image class="product-image" :src="product.image" mode="aspectFill" />
			</swiper-item>
		</swiper>
		
		<!-- 商品信息 -->
		<view class="product-info">
			<view class="price-row">
				<text class="product-price">¥{{product.price}}</text>
				<text class="product-stock">库存: {{product.stock}}</text>
			</view>
			<text class="product-name">{{product.name}}</text>
			<text class="product-desc">{{product.description}}</text>
		</view>
		
		<!-- 商品详情 -->
		<view class="detail-section">
			<text class="section-title">商品详情</text>
			<view class="detail-content">
				<text>【产品名称】{{product.name}}</text>
				<text>【产品描述】{{product.description}}</text>
				<text>【产地】河南省南阳市</text>
				<text>【储存方式】置于阴凉干燥处</text>
				<text>【温馨提示】如有质量问题请及时联系客服</text>
			</view>
		</view>
		
		<!-- 底部操作栏 -->
		<view class="bottom-bar">
			<view class="action-icons">
				<view class="action-icon" @click="goHome">
					<text class="icon">🏠</text>
					<text class="icon-text">首页</text>
				</view>
				<view class="action-icon" @click="goCart">
					<text class="icon">🛒</text>
					<text class="icon-text">购物车</text>
				</view>
			</view>
			<view class="action-btns">
				<view class="add-cart" @click="addToCart">加入购物车</view>
				<view class="buy-now" @click="buyNow">立即购买</view>
			</view>
		</view>
	</view>
</template>

<script>
export default {
	data() {
		return {
			product: null,
			quantity: 1,
			productId: null
		}
	},
	onLoad(options) {
		if (options.productId) {
			this.productId = parseInt(options.productId);
			this.loadProduct();
		}
	},
	methods: {
		loadProduct() {
			// 模拟商品数据
			const products = [
				{
					id: 1,
					name: '南阳烙画书签',
					description: '精美手工烙画，收藏送礼佳品',
					price: 29.9,
					stock: 100,
					image: 'https://img.freepik.com/free-photo/bookmark-with-minimalist-designs_23-2148947018.jpg?w=400&h=300&fit=crop',
					category: 'specialty'
				},
				{
					id: 2,
					name: '南阳黄牛肉干',
					description: '传统工艺，口感劲道',
					price: 68.0,
					stock: 50,
					image: 'https://img.freepik.com/free-photo/dried-beef-beef-jerky_1339-133012.jpg?w=400&h=300&fit=crop',
					category: 'snacks'
				},
				{
					id: 3,
					name: '猕猴桃果汁',
					description: '西峡特产，纯天然无添加',
					price: 12.8,
					stock: 200,
					image: 'https://img.freepik.com/free-photo/fresh-kiwi-juice-glass_1339-142004.jpg?w=400&h=300&fit=crop',
					category: 'drinks'
				},
				{
					id: 4,
					name: '镇平烧鸡',
					description: '百年老字号，香酥可口',
					price: 88.0,
					stock: 30,
					image: 'https://img.freepik.com/free-photo/roasted-chicken_1339-134994.jpg?w=400&h=300&fit=crop',
					category: 'snacks'
				},
				{
					id: 5,
					name: '内乡马山油茶',
					description: '传统风味，香浓可口',
					price: 35.0,
					stock: 80,
					image: 'https://img.freepik.com/free-photo/instant-noodles-with-vegetables_1339-134983.jpg?w=400&h=300&fit=crop',
					category: 'specialty'
				},
				{
					id: 6,
					name: '南阳玉雕摆件',
					description: '独山玉雕，工艺精湛',
					price: 168.0,
					stock: 20,
					image: 'https://img.freepik.com/free-photo/jade-carving-artwork_1339-135000.jpg?w=400&h=300&fit=crop',
					category: 'souvenirs'
				},
				{
					id: 7,
					name: '矿物质矿泉水',
					description: '天然山泉水，清甜甘冽',
					price: 3.5,
					stock: 500,
					image: 'https://img.freepik.com/free-photo/bottles-of-water_1339-134987.jpg?w=400&h=300&fit=crop',
					category: 'drinks'
				},
				{
					id: 8,
					name: '卧龙玉液酒',
					description: '52度浓香型白酒，500ml',
					price: 128.0,
					stock: 60,
					image: 'https://img.freepik.com/free-photo/liquor-bottles_1339-134990.jpg?w=400&h=300&fit=crop',
					category: 'drinks'
				},
				{
					id: 9,
					name: '香菇脆片',
					description: '即食零食，健康美味',
					price: 25.0,
					stock: 120,
					image: 'https://img.freepik.com/free-photo/crispy-mushroom-snacks_1339-134996.jpg?w=400&h=300&fit=crop',
					category: 'snacks'
				},
				{
					id: 10,
					name: '艾草足浴包',
					description: '养生保健，舒缓疲劳',
					price: 18.8,
					stock: 150,
					image: 'https://img.freepik.com/free-photo/herbal-tea-bags_1339-134999.jpg?w=400&h=300&fit=crop',
					category: 'souvenirs'
				}
			];
			
			this.product = products.find(p => p.id === this.productId);
			if (!this.product) {
				uni.showToast({
					title: '商品不存在',
					icon: 'none'
				});
				setTimeout(() => {
					uni.navigateBack();
				}, 1500);
			}
		},
		goHome() {
			uni.switchTab({
				url: '/pages/index/index'
			});
		},
		goCart() {
			uni.navigateTo({
				url: '/pages/shop/cart'
			});
		},
		addToCart() {
			let cart = uni.getStorageSync('shoppingCart') || [];
			const existingIndex = cart.findIndex(item => item.id === this.product.id);
			
			if (existingIndex > -1) {
				cart[existingIndex].quantity += this.quantity;
			} else {
				cart.push({
					...this.product,
					quantity: this.quantity
				});
			}
			
			uni.setStorageSync('shoppingCart', cart);
			uni.showToast({
				title: '已加入购物车',
				icon: 'success'
			});
		},
		buyNow() {
			// 直接购买：创建订单并跳转确认
			const orderItem = {
				...this.product,
				quantity: this.quantity,
				selected: true
			};
			uni.navigateTo({
				url: `/pages/shop/order?items=${encodeURIComponent(JSON.stringify([orderItem]))}`
			});
		}
	}
}
</script>

<style scoped>
.detail-container {
	min-height: 100vh;
	background: #f5f5f5;
	padding-bottom: 120rpx;
}

.product-swiper {
	width: 100%;
	height: 600rpx;
}

.product-image {
	width: 100%;
	height: 100%;
}

.product-info {
	background: #fff;
	padding: 30rpx;
	margin-bottom: 20rpx;
}

.price-row {
	display: flex;
	justify-content: space-between;
	align-items: center;
	margin-bottom: 20rpx;
}

.product-price {
	font-size: 48rpx;
	color: #ff6b6b;
	font-weight: bold;
}

.product-stock {
	font-size: 26rpx;
	color: #999;
}

.product-name {
	font-size: 36rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 15rpx;
}

.product-desc {
	font-size: 28rpx;
	color: #666;
	line-height: 1.6;
}

.detail-section {
	background: #fff;
	padding: 30rpx;
}

.section-title {
	font-size: 32rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 20rpx;
}

.detail-content {
	display: flex;
	flex-direction: column;
	gap: 15rpx;
}

.detail-content text {
	font-size: 28rpx;
	color: #666;
	line-height: 1.6;
}

.bottom-bar {
	position: fixed;
	bottom: 0;
	left: 0;
	right: 0;
	height: 100rpx;
	background: #fff;
	display: flex;
	align-items: center;
	padding: 0 30rpx;
	box-shadow: 0 -2rpx 10rpx rgba(0,0,0,0.05);
}

.action-icons {
	display: flex;
	gap: 40rpx;
	margin-right: 30rpx;
}

.action-icon {
	display: flex;
	flex-direction: column;
	align-items: center;
}

.icon {
	font-size: 40rpx;
}

.icon-text {
	font-size: 22rpx;
	color: #666;
	margin-top: 5rpx;
}

.action-btns {
	flex: 1;
	display: flex;
	gap: 20rpx;
}

.add-cart, .buy-now {
	flex: 1;
	height: 70rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 28rpx;
	border-radius: 35rpx;
}

.add-cart {
	background: #ff9500;
	color: #fff;
}

.buy-now {
	background: #ff6b6b;
	color: #fff;
}
</style>
