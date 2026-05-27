<template>
	<view class="content">
		<!-- 搜索栏 -->
		<view class="search-bar">
			<input type="text" class="search-input" v-model="searchKeyword" @confirm="search" placeholder="搜索景点、地址..." />
			<view class="search-btn" @click="search">搜索</view>
		</view>
		
		<!-- 搜索结果列表 -->
		<scroll-view scroll-y="true" class="search-results" v-show="showSearchResults">
			<view class='result-item' v-for='(item,index) in searchResults' :key='index' @click="selectLocation(item)">
				<view class="result-icon">📍</view>
				<view class="result-info">
					<text class="result-title">{{item.title}}</text>
					<text class="result-address">{{item.address}}</text>
				</view>
			</view>
		</scroll-view>
		
		<!-- 地图区域 -->
		<view class="map-container">
			<map 
				id="map" 
				class="map"
				:latitude="currentLatitude" 
				:longitude="currentLongitude" 
				:markers="markers"
				:polyline="polylines"
				:scale="16"
				show-location
				@markertap="onMarkerTap"
				@tap="onMapTap">
			</map>
			
			<!-- 功能按钮组 -->
			<view class="map-controls">
				<view class="control-btn" @click="onLocate">
					<text class="control-icon">📍</text>
					<text class="control-text">定位</text>
				</view>
				<view class="control-btn" @click="toggleRoutePanel">
					<text class="control-icon">🚗</text>
					<text class="control-text">路线</text>
				</view>
				<view class="control-btn" @click="toggleAudioGuide">
					<text class="control-icon">{{isAudioPlaying ? '⏹️' : '🔊'}}</text>
					<text class="control-text">{{isAudioPlaying ? '停止' : '讲解'}}</text>
				</view>
				<view class="control-btn" @click="enterVirtualTour">
					<text class="control-icon">VR</text>
					<text class="control-text">云游</text>
				</view>
			</view>
		</view>
		
		<!-- 路线规划面板 -->
		<view class="route-panel" v-show="showRoutePanel">
			<view class="panel-header">
				<text class="panel-title">路线规划</text>
				<view class="close-btn" @click.stop="showRoutePanel = false">×</view>
			</view>
			<view class="route-modes">
				<view 
					class="mode-item" 
					:class="{active: routeMode === 'walk'}"
					@click="routeMode = 'walk'">步行</view>
				<view 
					class="mode-item" 
					:class="{active: routeMode === 'drive'}"
					@click="routeMode = 'drive'">驾车</view>
			</view>
			<view class="route-info" v-if="routeInfo">
				<view class="route-summary">
					<text class="route-distance">{{routeInfo.distance}}</text>
					<text class="route-duration">{{routeInfo.duration}}</text>
				</view>
				<view class="route-steps">
					<view class="step-item" v-for="(step, index) in routeInfo.steps" :key="index">
						<view class="step-number">{{index + 1}}</view>
						<view class="step-content">
							<text class="step-direction">{{step.direction}}</text>
							<text class="step-instruction">{{step.instruction}}</text>
						</view>
					</view>
				</view>
			</view>
			<view class="route-empty" v-else>
				<text>请先选择目的地</text>
			</view>
		</view>
		
		<!-- 景点详情弹窗 -->
		<view class="modal-overlay" v-show="showAttractionDetail" @click="closeAttractionDetail">
			<view class="modal-content" @click.stop>
				<view class="modal-header">
					<text class="modal-title">{{selectedAttraction.name}}</text>
					<view class="close-btn" @click="closeAttractionDetail">×</view>
				</view>
				<scroll-view scroll-y="true" class="modal-body">
					<image class="attraction-image" :src="selectedAttraction.image" mode="aspectFill" />
					<view class="attraction-info">
						<view class="info-row">
							<text class="info-label">📍 地址</text>
							<text class="info-value">{{selectedAttraction.address}}</text>
						</view>
						<view class="info-row">
							<text class="info-label">🕐 开放时间</text>
							<text class="info-value">{{selectedAttraction.openTime}}</text>
						</view>
						<view class="info-row">
							<text class="info-label">🎫 门票</text>
							<text class="info-value">{{selectedAttraction.ticket}}</text>
						</view>
					</view>
					<view class="attraction-description">
						<text class="description-title">景点介绍</text>
						<text class="description-content">{{selectedAttraction.description}}</text>
					</view>
				</scroll-view>
				<view class="modal-footer">
					<view class="modal-btn" @click="startAudioGuide">🔊 语音讲解</view>
					<view class="modal-btn primary" @click="startDirectNavigation">🚀 去这里</view>
				</view>
			</view>
		</view>
		
		<!-- 云游体验弹窗 -->
		<view class="modal-overlay" v-show="showVirtualTour" @click="showVirtualTour = false">
			<view class="virtual-tour-content" @click.stop>
				<view class="tour-header">
					<text class="tour-title">🏞️ 云游体验</text>
					<view class="close-btn" @click="showVirtualTour = false">×</view>
				</view>
				<scroll-view scroll-y="true" class="tour-gallery">
					<view class="tour-item" v-for="(spot, index) in virtualTourSpots" :key="index" @click="playSpotVideo(spot)">
						<image 
							class="tour-image" 
							:src="spot.image" 
							mode="aspectFill"
							@error="handleImageError(index)"
						/>
						<view class="tour-overlay">
							<view class="play-icon">▶</view>
							<text class="tour-spot-name">{{spot.name}}</text>
							<text class="tour-spot-desc">{{spot.description}}</text>
						</view>
					</view>
				</scroll-view>
			</view>
		</view>
		
		<!-- 视频播放弹窗 -->
		<view class="modal-overlay" v-show="showVideoPlayer" @click="closeVideoPlayer">
			<view class="video-player-content" @click.stop>
				<view class="video-player-header">
					<text class="video-player-title">🎬 {{currentVideo.name}}</text>
					<view class="close-btn" @click="closeVideoPlayer">×</view>
				</view>
				<view class="video-player-body">
					<video 
						id="videoPlayer"
						class="video-player" 
						:src="currentVideo.videoUrl" 
						:poster="currentVideo.image"
						controls
						autoplay
						loop
						show-center-play-btn
						@error="onVideoError"
					/>
				</view>
				<view class="video-player-footer">
					<text class="video-desc">{{currentVideo.description}}</text>
				</view>
			</view>
		</view>
	</view>
</template>

<script>
var QQMapWX = require('../../common/qqmap/qqmap-wx-jssdk.min.js');
var qqmapsdk;
var audioManager;

export default {
	data() {
		return {
			// 搜索相关
			searchKeyword: '',
			searchResults: [],
			showSearchResults: false,
			
			// 地图相关
			currentLatitude: 23.099994,
			currentLongitude: 113.324520,
			destinationLat: null,
			destinationLng: null,
			destinationName: '',
			
			// 标记点
			markers: [],
			polylines: [],
			
			// 路线规划
			showRoutePanel: false,
			routeMode: 'walk',
			routeInfo: null,
			
			// 语音讲解
			isAudioPlaying: false,
			currentAudioText: '',
			
			// 景点详情
			showAttractionDetail: false,
			selectedAttraction: {},
			
			// 云游体验
			showVirtualTour: false,
			showVideoPlayer: false,
			currentVideo: {
				name: '',
				description: '',
				image: ''
			},
			virtualTourSpots: [
				{
					name: '景点A全景',
					description: '360度全景展示',
					image: 'https://images.unsplash.com/photo-1441974231531-c6227db76b6e?w=800&h=400&fit=crop',
					videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4'
					
				},
				{
					name: '景点B导览',
					description: '沉浸式导览体验',
					image: 'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=800&h=400&fit=crop',
					videoUrl: 'https://www.w3schools.com/html/movie.mp4'
				},
				{
					name: '景点C探秘',
					description: '深度探秘之旅',
					image: 'https://images.unsplash.com/photo-1469474968028-56623f02e42e?w=800&h=400&fit=crop',
					videoUrl: 'https://www.w3schools.com/html/mov_bbb.mp4'
				}
			],
			
			// 模拟景点数据
			attractions: [
				{
					id: 1,
					name: '白云山风景区',
					latitude: 23.1818,
					longitude: 113.3168,
					address: '广州市白云区广园中路801号',
					openTime: '06:00-22:00',
					ticket: '5元',
					description: '白云山是南粤名山之一，自古就有"羊城第一秀"之称。山体相当宽阔，由30多座山峰组成，为广东最高峰九连山的支脉。面积20.98平方公里，主峰摩星岭高382米。白云山是广州市风景区行业的第一家国家AAAAA级旅游景区，也是广州市唯一同时拥有全国文明风景旅游区、国家AAAAA级旅游景区两项荣誉的景区。',
					image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Baiyun%20Mountain%20scenic%20area%20Guangzhou%20China&image_size=landscape_16_9'
				},
				{
					id: 2,
					name: '广州塔',
					latitude: 23.1141,
					longitude: 113.3230,
					address: '广州市海珠区阅江西路222号',
					openTime: '09:30-22:30',
					ticket: '150元起',
					description: '广州塔又称广州新电视塔，昵称小蛮腰。位于广州市海珠区（艺洲岛）赤岗塔附近，距离珠江南岸125米，与珠江新城、花城广场、海心沙岛隔江相望。广州塔塔身主体高454米，天线桅杆高146米，总高度600米。是中国第一高塔，世界第二高塔，仅次于东京晴空塔。',
					image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Canton%20Tower%20Guangzhou%20night%20view&image_size=landscape_16_9'
				},
				{
					id: 3,
					name: '陈家祠',
					latitude: 23.1353,
					longitude: 113.2626,
					address: '广州市荔湾区中山七路恩龙里34号',
					openTime: '08:30-17:30',
					ticket: '10元',
					description: '陈家祠是中国清代宗祠建筑。原称陈氏书院，建于清光绪十四年（1888年），建成于光绪二十年（1894年），是广东省各地陈氏宗族共同捐资兴建的"合族祠"，为陈氏宗族子弟赴省城备考科举、候任、交纳赋税、诉讼等事务提供临时居所。陈家祠是广东现存规模最大、保存最完整、装饰最精美的中国清代宗祠建筑，现为广东民间工艺博物馆。',
					image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=Chen%20Family%20Ancestral%20Hall%20Guangzhou%20traditional%20architecture&image_size=landscape_16_9'
				}
			]
		}
	},
	onLoad() {
		// 实例化腾讯地图SDK
		qqmapsdk = new QQMapWX({
			key: 'Y77BZ-RDDYJ-TKLFM-KPSXB-3AXPJ-QHFD4'
		});
		
		// 初始化语音管理器
		audioManager = uni.getInnerAudioContext();
		audioManager.onEnded(() => {
			this.isAudioPlaying = false;
		});
		audioManager.onError((err) => {
			console.error('语音播放错误:', err);
			this.isAudioPlaying = false;
		});
		
		// 获取当前位置
		this.getCurrentLocation();
		
		// 添加景点标记
		this.addAttractionMarkers();
	},
	onReady() {
		this.mapCtx = uni.createMapContext('map');
	},
	onUnload() {
		// 清理音频
		if (audioManager) {
			audioManager.stop();
			audioManager.destroy();
		}
	},
	methods: {
		// 获取当前位置
		getCurrentLocation() {
			uni.getLocation({
				type: 'gcj02',
				success: (res) => {
					this.currentLatitude = res.latitude;
					this.currentLongitude = res.longitude;
				},
				fail: (err) => {
					console.error('获取位置失败:', err);
					uni.showToast({
						title: '无法获取位置',
						icon: 'none'
					});
				}
			});
		},
		
		// 添加景点标记
		addAttractionMarkers() {
			this.markers = this.attractions.map((attraction, index) => ({
				id: index + 1,
				latitude: attraction.latitude,
				longitude: attraction.longitude,
				width: 40,
				height: 40,
				name: attraction.name,
				iconPath: '../../static/location.png',
				callout: {
					content: attraction.name,
					fontSize: 12,
					borderRadius: 5,
					bgColor: '#ffffff',
					padding: 5
				}
			}));
		},
		
		// 搜索地点
		search() {
			if (!this.searchKeyword.trim()) {
				this.showSearchResults = false;
				return;
			}
			
			var location = this.currentLatitude + "," + this.currentLongitude;
			qqmapsdk.search({
				keyword: this.searchKeyword,
				location: location,
				success: (res) => {
					this.searchResults = res.data;
					this.showSearchResults = true;
				},
				fail: (err) => {
					console.error('搜索失败:', err);
					uni.showToast({
						title: '搜索失败',
						icon: 'none'
					});
				}
			});
		},
		
		// 选择位置
		selectLocation(item) {
			this.destinationLat = item.location.lat;
			this.destinationLng = item.location.lng;
			this.destinationName = item.title;
			this.showSearchResults = false;
			
			// 移动地图到目的地
			if (this.mapCtx) {
				this.mapCtx.moveToLocation({
					latitude: item.location.lat,
					longitude: item.location.lng
				});
			}
			
			// 添加目的地标记
			this.markers = [{
				id: 99,
				latitude: item.location.lat,
				longitude: item.location.lng,
				width: 40,
				height: 40,
				name: item.title,
				iconPath: '../../static/location.png'
			}, ...this.markers];
			
			// 查询路线
			this.calculateRoute();
			
			// 显示路线规划面板
			this.showRoutePanel = true;
			
			// 显示景点详情弹窗
			this.selectedAttraction = {
				name: item.title,
				address: item.address,
				latitude: item.location.lat,
				longitude: item.location.lng,
				image: 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=beautiful%20tourist%20attraction&image_size=landscape_16_9',
				openTime: '全天开放',
				ticket: '免费',
				description: '这是一个美丽的景点，值得一游。'
			};
			this.showAttractionDetail = true;
		},
		
		// 计算路线
		calculateRoute() {
			if (!this.currentLatitude || !this.destinationLat) return;
			
			qqmapsdk.direction({
				mode: this.routeMode === 'walk' ? 'walking' : 'driving',
				from: {
					latitude: this.currentLatitude,
					longitude: this.currentLongitude
				},
				to: {
					latitude: this.destinationLat,
					longitude: this.destinationLng
				},
				success: (res) => {
					this.parseRouteResult(res);
				},
				fail: (err) => {
					console.error('路线查询失败:', err);
					uni.showToast({
						title: '路线查询失败',
						icon: 'none'
					});
				}
			});
		},
		
		// 解析路线结果
		parseRouteResult(res) {
			if (!res || !res.result || !res.result.routes || res.result.routes.length === 0) {
				return;
			}
			
			const route = res.result.routes[0];
			this.routeInfo = {
				distance: route.distance < 1000 ? route.distance + '米' : (route.distance / 1000).toFixed(1) + '公里',
				duration: Math.floor(route.duration / 60) + '分钟',
				steps: route.steps.map(step => ({
					direction: step.direction,
					instruction: step.instruction,
					distance: step.distance
				}))
			};
			
			// 绘制路线
			this.drawRoute(route);
		},
		
		// 绘制路线
		drawRoute(route) {
			const points = [];
			route.steps.forEach(step => {
				if (step.path) {
					step.path.forEach(point => {
						points.push({
							latitude: point.lat,
							longitude: point.lng
						});
					});
				}
			});
			
			this.polylines = [{
				points: points,
				color: '#52c41a',
				width: 5,
				dottedLine: false
			}];
		},
		
		// 地图标记点击
		onMarkerTap(e) {
			const markerId = e.detail.markerId;
			if (markerId === 99) return; // 跳过目的地标记
			
			// 防御性检查：确保 markerId 在有效范围内
			if (markerId < 1 || markerId > this.attractions.length) {
				console.error('无效的标记ID:', markerId);
				return;
			}
			
			const attraction = this.attractions[markerId - 1];
			if (attraction) {
				this.selectedAttraction = attraction;
				this.showAttractionDetail = true;
				// 设置目的地坐标，以便显示底部导航按钮
				this.destinationLat = attraction.latitude;
				this.destinationLng = attraction.longitude;
				this.destinationName = attraction.name;
				console.log('已设置目的地:', this.destinationName, this.destinationLat, this.destinationLng);
			}
		},
		
		// 地图点击
		onMapTap() {
			this.showSearchResults = false;
		},
		
		// 定位到当前位置
		onLocate() {
			uni.getLocation({
				type: 'gcj02',
				success: (res) => {
					this.currentLatitude = res.latitude;
					this.currentLongitude = res.longitude;
					
					// 添加当前位置标记点
					const currentLocationMarker = {
						id: 0, // 使用0作为当前位置标记的ID
						latitude: res.latitude,
						longitude: res.longitude,
						width: 44,
						height: 44,
						name: '我的位置',
						iconPath: '../../static/location.png',
						callout: {
							content: '📍 我的位置',
							fontSize: 12,
							borderRadius: 5,
							bgColor: '#07c160',
							color: '#ffffff',
							padding: 5
						}
					};
					
					// 检查是否已存在当前位置标记，如果存在则更新
					const existingIndex = this.markers.findIndex(m => m.id === 0);
					if (existingIndex !== -1) {
						this.markers[existingIndex] = currentLocationMarker;
					} else {
						this.markers = [currentLocationMarker, ...this.markers];
					}
					
					// 移动地图到当前位置
					setTimeout(() => {
						this.mapCtx.moveToLocation();
					}, 300);
					
					uni.showToast({
						title: '已定位',
						icon: 'success'
					});
				},
				fail: (err) => {
					console.error('获取位置失败:', err);
					uni.showToast({
						title: '无法获取位置',
						icon: 'none'
					});
				}
			});
		},
		
		// 切换路线面板
		toggleRoutePanel() {
			this.showRoutePanel = !this.showRoutePanel;
			if (this.showRoutePanel && this.destinationLat) {
				this.calculateRoute();
			}
		},
		
		// 切换语音讲解
		toggleAudioGuide() {
			if (this.isAudioPlaying) {
				this.stopAudio();
			} else if (this.selectedAttraction.description) {
				this.startAudioGuide();
			} else {
				uni.showToast({
					title: '请先选择景点',
					icon: 'none'
				});
			}
		},
		
		// 开始语音讲解
		startAudioGuide() {
			if (this.isAudioPlaying) return;
			
			if (!this.selectedAttraction.description) {
				uni.showToast({
					title: '暂无讲解内容',
					icon: 'none'
				});
				return;
			}
			
			this.isAudioPlaying = true;
			uni.showToast({
				title: '开始语音讲解',
				icon: 'none'
			});
			
			// 使用文字转语音
			// 注意：微信小程序需要使用语音合成API
			// 这里用模拟方式展示
			setTimeout(() => {
				uni.showToast({
					title: '讲解完成',
					icon: 'none'
				});
				this.isAudioPlaying = false;
			}, 3000);
		},
		
		// 停止语音
		stopAudio() {
			this.isAudioPlaying = false;
			if (audioManager) {
				audioManager.stop();
			}
		},
		
		// 进入云游体验
		enterVirtualTour() {
			this.showVirtualTour = true;
		},
		
		// 播放景点视频
		playSpotVideo(spot) {
			console.log('点击播放视频:', spot);
			this.currentVideo = {
				name: spot.name,
				description: spot.description,
				image: spot.image,
				videoUrl: spot.videoUrl
			};
			this.showVideoPlayer = true;
			uni.showToast({
				title: `即将播放：${spot.name}`,
				icon: 'none',
				duration: 1500
			});
		},
		
		// 关闭视频播放
		closeVideoPlayer() {
			this.showVideoPlayer = false;
		},
		
		// 播放视频
		playVideo() {
			console.log('点击播放按钮');
			uni.showToast({
				title: `🎬 正在播放：${this.currentVideo.name}`,
				icon: 'none',
				duration: 2000
			});
		},
		
		// 视频播放错误处理
		onVideoError(e) {
			console.error('视频播放错误:', e);
			uni.showToast({
				title: '视频加载失败',
				icon: 'none'
			});
		},
		
		// 图片加载失败处理
		handleImageError(index) {
			console.log('图片加载失败:', index);
			// 使用默认图片
			this.virtualTourSpots[index].image = 'https://neeko-copilot.bytedance.net/api/text_to_image?prompt=beautiful%20tourist%20attraction%20scenic%20spot&image_size=landscape_16_9';
		},
		
		// 关闭景点详情
		closeAttractionDetail() {
			this.showAttractionDetail = false;
			this.stopAudio();
		},
		
		// 导航到景点
		goToAttraction() {
			// 先显示一个提示，确认点击事件被触发
			uni.showToast({
				title: '正在导航...',
				icon: 'loading',
				duration: 1000
			});
			
			console.log('goToAttraction called');
			console.log('selectedAttraction:', this.selectedAttraction);
			console.log('latitude:', this.selectedAttraction && this.selectedAttraction.latitude ? this.selectedAttraction.latitude : 'undefined');
			console.log('longitude:', this.selectedAttraction && this.selectedAttraction.longitude ? this.selectedAttraction.longitude : 'undefined');
			
			if (this.selectedAttraction && this.selectedAttraction.latitude && this.selectedAttraction.longitude) {
				this.destinationLat = this.selectedAttraction.latitude;
				this.destinationLng = this.selectedAttraction.longitude;
				this.destinationName = this.selectedAttraction.name;
				this.showAttractionDetail = false;
				this.showRoutePanel = true;
				this.startNavigation();
			} else {
				uni.showToast({
					title: '景点信息不完整',
					icon: 'none'
				});
			}
		},
		
		// 直接导航方法 - 直接使用已设置的目的地坐标
		startDirectNavigation() {
			console.log('startDirectNavigation called');
			console.log('destinationLat:', this.destinationLat);
			console.log('destinationLng:', this.destinationLng);
			console.log('destinationName:', this.destinationName);
			
			if (!this.destinationLat || !this.destinationLng) {
				uni.showToast({
					title: '请先选择目的地',
					icon: 'none'
				});
				return;
			}
			
			uni.showToast({
				title: '正在打开=...',
				icon: 'loading',
				duration: 1500
			});
			
			const lat = this.destinationLat;
			const lng = this.destinationLng;
			const name = encodeURIComponent(this.destinationName || '目标位置');
			const url = `qqmap://map/routeplan?type=${this.routeMode === 'walk' ? 'walk' : 'drive'}&to=${name}&tocoord=${lat},${lng}&referer=Y77BZ-RDDYJ-TKLFM-KPSXB-3AXPJ-QHFD4`;
			
			this.showAttractionDetail = false;
			
			uni.openURL({
				url: url,
				success: () => {
					console.log('打开腾讯地图成功');
				},
				fail: () => {
					console.log('腾讯地图未安装，使用系统地图');
					uni.openLocation({
						latitude: lat,
						longitude: lng,
						name: decodeURIComponent(name),
						scale: 18
					});
				}
			});
		},
		
		// 开始导航 - 直接使用腾讯地图
		startNavigation() {
			if (!this.destinationLat || !this.destinationLng) {
				uni.showToast({
					title: '请先选择目的地',
					icon: 'none'
				});
				return;
			}
			
			const lat = this.destinationLat;
			const lng = this.destinationLng;
			const name = encodeURIComponent(this.destinationName || '目标位置');
			const url = `qqmap://map/routeplan?type=${this.routeMode === 'walk' ? 'walk' : 'drive'}&to=${name}&tocoord=${lat},${lng}&referer=Y77BZ-RDDYJ-TKLFM-KPSXB-3AXPJ-QHFD4`;
			
			uni.openURL({
				url: url,
				success: () => {
					console.log('打开腾讯地图成功');
				},
				fail: () => {
					// 如果腾讯地图未安装，使用系统地图
					uni.openLocation({
						latitude: lat,
						longitude: lng,
						name: decodeURIComponent(name),
						scale: 18
					});
				}
			});
		}
	}
}
</script>

<style>
.content {
	display: flex;
	flex-direction: column;
	height: 100vh;
	background: #f5f5f5;
}

/* 搜索栏 */
.search-bar {
	display: flex;
	padding: 10rpx 20rpx;
	background: #fff;
	align-items: center;
	gap: 10rpx;
}

.search-input {
	flex: 1;
	height: 70rpx;
	background: #eee;
	border-radius: 35rpx;
	padding: 0 20rpx;
	font-size: 28rpx;
}

.search-btn {
	height: 70rpx;
	width: 120rpx;
	background: #07c160;
	color: #fff;
	border-radius: 35rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 28rpx;
}

/* 搜索结果 */
.search-results {
	position: fixed;
	top: 90rpx;
	left: 0;
	right: 0;
	max-height: 400rpx;
	background: #fff;
	z-index: 100;
	border-top: 1rpx solid #eee;
}

.result-item {
	display: flex;
	align-items: center;
	padding: 20rpx;
	border-bottom: 1rpx solid #f0f0f0;
	gap: 15rpx;
}

.result-icon {
	font-size: 36rpx;
}

.result-info {
	flex: 1;
}

.result-title {
	font-size: 30rpx;
	font-weight: bold;
	color: #333;
	display: block;
}

.result-address {
	font-size: 24rpx;
	color: #999;
	display: block;
	margin-top: 5rpx;
}

/* 地图容器 */
.map-container {
	flex: 1;
	position: relative;
}

.map {
	width: 100%;
	height: 100%;
}

/* 地图控制按钮 */
.map-controls {
	position: absolute;
	right: 20rpx;
	bottom: 200rpx;
	display: flex;
	flex-direction: column;
	gap: 15rpx;
}

.control-btn {
	width: 100rpx;
	height: 100rpx;
	background: rgba(255, 255, 255, 0.9);
	border-radius: 50%;
	display: flex;
	flex-direction: column;
	align-items: center;
	justify-content: center;
	box-shadow: 0 2rpx 10rpx rgba(0,0,0,0.1);
}

.control-icon {
	font-size: 32rpx;
}

.control-text {
	font-size: 20rpx;
	color: #666;
	margin-top: 2rpx;
}

/* 路线面板 */
.route-panel {
	position: fixed;
	bottom: 0;
	left: 0;
	right: 0;
	background: #fff;
	border-radius: 20rpx 20rpx 0 0;
	padding-bottom: env(safe-area-inset-bottom);
	z-index: 200;
	max-height: 60vh;
	overflow: hidden;
	display: flex;
	flex-direction: column;
}

.panel-header {
	display: flex;
	align-items: center;
	justify-content: space-between;
	padding: 20rpx 30rpx;
	border-bottom: 1rpx solid #eee;
}

.panel-title {
	font-size: 32rpx;
	font-weight: bold;
	color: #333;
}

.close-btn {
	font-size: 40rpx;
	color: #999;
	line-height: 1;
}

.route-modes {
	display: flex;
	padding: 15rpx 30rpx;
	gap: 20rpx;
	border-bottom: 1rpx solid #eee;
}

.mode-item {
	flex: 1;
	height: 60rpx;
	background: #f5f5f5;
	border-radius: 30rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 28rpx;
	color: #666;
}

.mode-item.active {
	background: #07c160;
	color: #fff;
}

.route-info {
	flex: 1;
	overflow-y: auto;
	padding: 20rpx 30rpx;
}

.route-summary {
	display: flex;
	gap: 30rpx;
	margin-bottom: 20rpx;
}

.route-distance, .route-duration {
	font-size: 28rpx;
	color: #333;
	padding: 10rpx 20rpx;
	background: #f5f5f5;
	border-radius: 20rpx;
}

.route-steps {
	display: flex;
	flex-direction: column;
	gap: 15rpx;
}

.step-item {
	display: flex;
	gap: 15rpx;
}

.step-number {
	width: 40rpx;
	height: 40rpx;
	background: #07c160;
	color: #fff;
	border-radius: 50%;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 24rpx;
	flex-shrink: 0;
}

.step-content {
	flex: 1;
}

.step-direction {
	font-size: 28rpx;
	color: #333;
	display: block;
	font-weight: bold;
}

.step-instruction {
	font-size: 24rpx;
	color: #666;
	display: block;
	margin-top: 5rpx;
}

.route-empty {
	padding: 40rpx;
	text-align: center;
	color: #999;
	font-size: 28rpx;
}

/* 弹窗遮罩 */
.modal-overlay {
	position: fixed;
	top: 0;
	left: 0;
	right: 0;
	bottom: 0;
	background: rgba(0,0,0,0.5);
	z-index: 300;
	display: flex;
	align-items: flex-end;
}

.modal-content {
	width: 100%;
	background: #fff;
	border-radius: 20rpx 20rpx 0 0;
	max-height: 80vh;
	display: flex;
	flex-direction: column;
	padding-bottom: env(safe-area-inset-bottom);
}

.modal-header {
	display: flex;
	align-items: center;
	justify-content: space-between;
	padding: 20rpx 30rpx;
	border-bottom: 1rpx solid #eee;
}

.modal-title {
	font-size: 32rpx;
	font-weight: bold;
	color: #333;
}

.modal-body {
	flex: 1;
	overflow-y: auto;
}

.attraction-image {
	width: 100%;
	height: 300rpx;
}

.attraction-info {
	padding: 20rpx 30rpx;
}

.info-row {
	display: flex;
	justify-content: space-between;
	padding: 10rpx 0;
	border-bottom: 1rpx solid #f5f5f5;
}

.info-label {
	font-size: 26rpx;
	color: #999;
}

.info-value {
	font-size: 26rpx;
	color: #333;
}

.attraction-description {
	padding: 20rpx 30rpx;
}

.description-title {
	font-size: 28rpx;
	font-weight: bold;
	color: #333;
	display: block;
	margin-bottom: 10rpx;
}

.description-content {
	font-size: 26rpx;
	color: #666;
	line-height: 1.6;
}

.modal-footer {
	display: flex;
	gap: 20rpx;
	padding: 20rpx 30rpx;
	border-top: 1rpx solid #eee;
}

.modal-btn {
	flex: 1;
	height: 80rpx;
	background: #f5f5f5;
	border-radius: 40rpx;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 28rpx;
	color: #666;
}

.modal-btn.primary {
	background: #07c160;
	color: #fff;
}

.start-nav-btn {
	margin: 20rpx 30rpx;
	height: 88rpx;
	border-radius: 44rpx;
	font-size: 32rpx;
	background: linear-gradient(135deg, #5657B0, #8B5CF6);
	color: #fff;
}

/* 云游体验 */
.virtual-tour-content {
	width: 100%;
	background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
	height: 100vh;
	display: flex;
	flex-direction: column;
}

.tour-header {
	display: flex;
	align-items: center;
	justify-content: space-between;
	padding: 30rpx;
}

.tour-title {
	font-size: 36rpx;
	font-weight: bold;
	color: #fff;
}

.tour-gallery {
	flex: 1;
	padding: 20rpx;
	display: flex;
	flex-direction: column;
	gap: 20rpx;
}

.tour-item {
	position: relative;
	height: 300rpx;
	border-radius: 10rpx;
	overflow: hidden;
}

.tour-image {
	width: 100%;
	height: 100%;
}

.tour-overlay {
	position: absolute;
	bottom: 0;
	left: 0;
	right: 0;
	background: linear-gradient(transparent, rgba(0,0,0,0.7));
	padding: 30rpx 20rpx;
}

.tour-spot-name {
	font-size: 30rpx;
	font-weight: bold;
	color: #fff;
	display: block;
}

.tour-spot-desc {
	font-size: 24rpx;
	color: rgba(255,255,255,0.8);
	display: block;
	margin-top: 5rpx;
}

.play-icon {
	width: 50rpx;
	height: 50rpx;
	background: rgba(255,255,255,0.9);
	border-radius: 50%;
	display: flex;
	align-items: center;
	justify-content: center;
	font-size: 24rpx;
	color: #07c160;
	margin-bottom: 10rpx;
}

.video-player-content {
	width: 100%;
	background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
	height: 80vh;
	border-radius: 20rpx 20rpx 0 0;
	display: flex;
	flex-direction: column;
}

.video-player-header {
	display: flex;
	align-items: center;
	justify-content: space-between;
	padding: 30rpx;
	border-bottom: 1rpx solid rgba(255,255,255,0.1);
}

.video-player-title {
	font-size: 32rpx;
	font-weight: bold;
	color: #fff;
}

.video-player-body {
	flex: 1;
	position: relative;
	display: flex;
	align-items: center;
	justify-content: center;
}

.video-cover {
	width: 100%;
	height: 100%;
	position: absolute;
	top: 0;
	left: 0;
}

.video-placeholder {
	position: absolute;
	width: 120rpx;
	height: 120rpx;
	background: rgba(0,0,0,0.6);
	border-radius: 50%;
	display: flex;
	flex-direction: column;
	align-items: center;
	justify-content: center;
	z-index: 10;
}

.play-big-icon {
	font-size: 50rpx;
	color: #fff;
}

.video-tip {
	font-size: 20rpx;
	color: rgba(255,255,255,0.8);
	margin-top: 5rpx;
}

.video-player-footer {
	padding: 30rpx;
	border-top: 1rpx solid rgba(255,255,255,0.1);
}

.video-desc {
	font-size: 26rpx;
	color: rgba(255,255,255,0.8);
	line-height: 1.5;
}

.video-player {
	width: 100%;
	height: 100%;
	background: #000;
}

</style>
