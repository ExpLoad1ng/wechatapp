/*
 Navicat Premium Data Transfer

 Source Server         : 本机环境localhost
 Source Server Type    : MySQL
 Source Server Version : 80042
 Source Host           : localhost:3306
 Source Schema         : springbootfkle8

 Target Server Type    : MySQL
 Target Server Version : 80042
 File Encoding         : 65001

 Date: 16/05/2026 23:23:36
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for aboutus
-- ----------------------------
DROP TABLE IF EXISTS `aboutus`;
CREATE TABLE `aboutus`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '标题',
  `subtitle` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '副标题',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '内容',
  `picture1` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '图片1',
  `picture2` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '图片2',
  `picture3` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '图片3',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '关于我们' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of aboutus
-- ----------------------------
INSERT INTO `aboutus` VALUES (1, '2030-02-11 16:47:16', '关于我们', 'ABOUT US', '不管你想要怎样的生活，你都要去努力争取，不多尝试一些事情怎么知道自己适合什么、不适合什么呢?\n你说你喜欢读书，让我给你列书单，你还问我哪里有那么多时间看书;你说自己梦想的职业是广告文案，问我如何成为一个文案，应该具备哪些素质;你说你计划晨跑，但总是因为学习、工作辛苦或者身体不舒服第二天起不了床;你说你一直梦想一个人去长途旅行，但是没钱，父母觉得危险。其实，我已经厌倦了你这样说说而已的把戏，我觉得就算我告诉你如何去做，你也不会照做，因为你根本什么都不做。', 'upload/aboutus_picture1.jpg', 'upload/aboutus_picture2.jpg', 'upload/aboutus_picture3.jpg');

-- ----------------------------
-- Table structure for config
-- ----------------------------
DROP TABLE IF EXISTS `config`;
CREATE TABLE `config`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `name` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '配置参数名称',
  `value` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '配置参数值',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '配置文件' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of config
-- ----------------------------
INSERT INTO `config` VALUES (1, 'picture1', 'upload/picture1.jpg');
INSERT INTO `config` VALUES (2, 'picture2', 'upload/picture2.jpg');
INSERT INTO `config` VALUES (3, 'picture3', 'upload/picture3.jpg');

-- ----------------------------
-- Table structure for discussjingdianxinxi
-- ----------------------------
DROP TABLE IF EXISTS `discussjingdianxinxi`;
CREATE TABLE `discussjingdianxinxi`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `refid` bigint NOT NULL COMMENT '关联表id',
  `userid` bigint NOT NULL COMMENT '用户id',
  `avatarurl` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  `nickname` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '用户名',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '评论内容',
  `reply` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复内容',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '景点信息评论表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of discussjingdianxinxi
-- ----------------------------

-- ----------------------------
-- Table structure for discusslvyouyouji
-- ----------------------------
DROP TABLE IF EXISTS `discusslvyouyouji`;
CREATE TABLE `discusslvyouyouji`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `refid` bigint NOT NULL COMMENT '关联表id',
  `userid` bigint NOT NULL COMMENT '用户id',
  `avatarurl` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  `nickname` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '用户名',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '评论内容',
  `reply` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复内容',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '旅游游记评论表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of discusslvyouyouji
-- ----------------------------

-- ----------------------------
-- Table structure for discussyonghugonglve
-- ----------------------------
DROP TABLE IF EXISTS `discussyonghugonglve`;
CREATE TABLE `discussyonghugonglve`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `refid` bigint NOT NULL COMMENT '关联表id',
  `userid` bigint NOT NULL COMMENT '用户id',
  `avatarurl` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  `nickname` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '用户名',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '评论内容',
  `reply` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复内容',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户攻略评论表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of discussyonghugonglve
-- ----------------------------

-- ----------------------------
-- Table structure for discussyonghuyouji
-- ----------------------------
DROP TABLE IF EXISTS `discussyonghuyouji`;
CREATE TABLE `discussyonghuyouji`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `refid` bigint NOT NULL COMMENT '关联表id',
  `userid` bigint NOT NULL COMMENT '用户id',
  `avatarurl` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  `nickname` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '用户名',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '评论内容',
  `reply` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复内容',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户游记评论表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of discussyonghuyouji
-- ----------------------------

-- ----------------------------
-- Table structure for discussyouwangonglve
-- ----------------------------
DROP TABLE IF EXISTS `discussyouwangonglve`;
CREATE TABLE `discussyouwangonglve`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `refid` bigint NOT NULL COMMENT '关联表id',
  `userid` bigint NOT NULL COMMENT '用户id',
  `avatarurl` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  `nickname` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '用户名',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '评论内容',
  `reply` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复内容',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '游玩攻略评论表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of discussyouwangonglve
-- ----------------------------

-- ----------------------------
-- Table structure for jingdianfenlei
-- ----------------------------
DROP TABLE IF EXISTS `jingdianfenlei`;
CREATE TABLE `jingdianfenlei`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `jingdianfenlei` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '景点分类',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 59 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '景点分类' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of jingdianfenlei
-- ----------------------------
INSERT INTO `jingdianfenlei` VALUES (51, '2030-02-11 16:47:15', '自然景观类');
INSERT INTO `jingdianfenlei` VALUES (52, '2030-02-11 16:47:15', '人文景观类');
INSERT INTO `jingdianfenlei` VALUES (53, '2030-02-11 16:47:15', '观光游览类');
INSERT INTO `jingdianfenlei` VALUES (54, '2030-02-11 16:47:15', 'AAAAA级景区');
INSERT INTO `jingdianfenlei` VALUES (55, '2030-02-11 16:47:15', '国家公园');
INSERT INTO `jingdianfenlei` VALUES (56, '2030-02-11 16:47:15', '城市景点');
INSERT INTO `jingdianfenlei` VALUES (57, '2030-02-11 16:47:15', '文化遗产');
INSERT INTO `jingdianfenlei` VALUES (58, '2030-02-11 16:47:15', '网红打卡');

-- ----------------------------
-- Table structure for jingdianmenpiao
-- ----------------------------
DROP TABLE IF EXISTS `jingdianmenpiao`;
CREATE TABLE `jingdianmenpiao`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `jingdianmingcheng` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '景点名称',
  `jingdianfenlei` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '景点分类',
  `jingdiandizhi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '景点地址',
  `menpiaojiage` float NULL DEFAULT NULL COMMENT '门票价格',
  `menpiaoshuliang` int NOT NULL COMMENT '购买数量',
  `yingfujine` float NULL DEFAULT NULL COMMENT '应付金额',
  `erweima` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '二维码',
  `zhanghao` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '账号',
  `xingming` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '姓名',
  `shoujihaoma` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '手机号码',
  `beizhu` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '备注',
  `xiadanshijian` date NULL DEFAULT NULL COMMENT '下单时间',
  `sfsh` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT '待审核' COMMENT '是否审核',
  `shhf` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '审核回复',
  `ispay` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT '未支付' COMMENT '是否支付',
  `userid` bigint NULL DEFAULT NULL COMMENT '用户id',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 69 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '景点门票' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of jingdianmenpiao
-- ----------------------------
INSERT INTO `jingdianmenpiao` VALUES (61, '2030-02-11 16:47:15', '南阳卧龙岗武侯祠', '	人文景观、历史古迹 (全国重点文物保护单位，国家AAAA级景区)', '河南省南阳市卧龙区卧龙路766号', 1, 1, 1, 'upload/jingdianmenpiao_erweima1.jpg,upload/jingdianmenpiao_erweima2.jpg,upload/jingdianmenpiao_erweima3.jpg', '账号1', '姓名1', '手机号码1', '备注1', '2030-02-11', '是', '', '未支付', 1);
INSERT INTO `jingdianmenpiao` VALUES (62, '2030-02-11 16:47:15', '南阳府衙博物馆', '人文景观、历史古迹 (全国重点文物保护单位，国家AAA级景区)', '河南省南阳市宛城区民主街100号', 2, 2, 2, 'upload/jingdianmenpiao_erweima2.jpg,upload/jingdianmenpiao_erweima3.jpg,upload/jingdianmenpiao_erweima4.jpg', '账号2', '姓名2', '手机号码2', '备注2', '2030-02-11', '是', '', '未支付', 2);
INSERT INTO `jingdianmenpiao` VALUES (63, '2030-02-11 16:47:15', '张仲景博物院（医圣祠）', '人文景观、纪念性建筑 (全国重点文物保护单位，国家AAA级景区)', '河南省南阳市宛城区医圣祠街7号', 3, 3, 3, 'upload/jingdianmenpiao_erweima3.jpg,upload/jingdianmenpiao_erweima4.jpg,upload/jingdianmenpiao_erweima5.jpg', '账号3', '姓名3', '手机号码3', '备注3', '2030-02-11', '是', '', '未支付', 3);
INSERT INTO `jingdianmenpiao` VALUES (64, '2030-02-11 16:47:15', '南阳市汉画馆', '人文景观、博物馆 (国家一级博物馆)', '河南省南阳市卧龙区汉画街398号', 4, 4, 4, 'upload/jingdianmenpiao_erweima4.jpg,upload/jingdianmenpiao_erweima5.jpg,upload/jingdianmenpiao_erweima6.jpg', '账号4', '姓名4', '手机号码4', '备注4', '2030-02-11', '是', '', '未支付', 4);
INSERT INTO `jingdianmenpiao` VALUES (65, '2030-02-11 16:47:15', '西峡恐龙遗迹园', '自然景观、主题公园 (国家AAAAA级景区)', '河南省南阳市西峡县丹水镇三里庙村', 5, 5, 5, 'upload/jingdianmenpiao_erweima5.jpg,upload/jingdianmenpiao_erweima6.jpg,upload/jingdianmenpiao_erweima7.jpg', '账号5', '姓名5', '手机号码5', '备注5', '2030-02-11', '是', '', '未支付', 5);
INSERT INTO `jingdianmenpiao` VALUES (66, '2030-02-11 16:47:15', '内乡县衙', '人文景观、历史古迹 (全国重点文物保护单位，国家AAAA级景区)', '河南省南阳市内乡县城东大街', 6, 6, 6, 'upload/jingdianmenpiao_erweima6.jpg,upload/jingdianmenpiao_erweima7.jpg,upload/jingdianmenpiao_erweima8.jpg', '账号6', '姓名6', '手机号码6', '备注6', '2030-02-11', '是', '', '未支付', 6);
INSERT INTO `jingdianmenpiao` VALUES (67, '2030-02-11 16:47:15', '南阳月季博览园', '自然景观、植物园', '	河南省南阳市卧龙区孔明北路（南阳独山收费站南侧）', 7, 7, 7, 'upload/jingdianmenpiao_erweima7.jpg,upload/jingdianmenpiao_erweima8.jpg,upload/jingdianmenpiao_erweima9.jpg', '账号7', '姓名7', '手机号码7', '备注7', '2030-02-11', '是', '', '未支付', 7);
INSERT INTO `jingdianmenpiao` VALUES (68, '2030-02-11 16:47:15', '社旗山陕会馆', '人文景观、古建筑 (全国重点文物保护单位，国家AAAA级景区)', '河南省南阳市社旗县赊店古镇永庆街', 8, 8, 8, 'upload/jingdianmenpiao_erweima8.jpg,upload/jingdianmenpiao_erweima9.jpg,upload/jingdianmenpiao_erweima10.jpg', '账号8', '姓名8', '手机号码8', '备注8', '2030-02-11', '是', '', '未支付', 8);
INSERT INTO `jingdianmenpiao` VALUES (1778923414027, '2026-05-16 17:23:33', '南阳卧龙岗武侯祠', '	人文景观、历史古迹 (全国重点文物保护单位，国家AAAA级景区)', '河南省南阳市卧龙区卧龙路766号', 60, 1, 60, '', '账号1', '姓名1', '13823888881', '', '2026-05-16', '是', '12', '已支付', 11);

-- ----------------------------
-- Table structure for jingdianxinxi
-- ----------------------------
DROP TABLE IF EXISTS `jingdianxinxi`;
CREATE TABLE `jingdianxinxi`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `jingdianmingcheng` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '景点名称',
  `jingdianfenlei` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '景点分类',
  `jingdiantupian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '景点图片',
  `jingdiandizhi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '景点地址',
  `jingdianjianjie` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '景点简介',
  `jingdianxiangqing` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '景点详情',
  `menpiaojiage` float NOT NULL COMMENT '门票价格',
  `menpiaoshuliang` int NOT NULL COMMENT '门票数量',
  `kaifangshijian` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '开放时间',
  `lianxidianhua` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '联系电话',
  `yuyanbobao` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '语言播报',
  `faburiqi` date NULL DEFAULT NULL COMMENT '发布日期',
  `clicktime` datetime NULL DEFAULT NULL COMMENT '最近点击时间',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 49 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '景点信息' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of jingdianxinxi
-- ----------------------------
INSERT INTO `jingdianxinxi` VALUES (41, '2030-02-11 16:47:15', '南阳卧龙岗武侯祠', '	人文景观、历史古迹 (全国重点文物保护单位，国家AAAA级景区)', 'upload/jingdianxinxi_jingdiantupian1.jpg,upload/jingdianxinxi_jingdiantupian2.jpg,upload/jingdianxinxi_jingdiantupian3.jpg', '河南省南阳市卧龙区卧龙路766号', '为纪念三国时期杰出的政治家、军事家诸葛亮而建的大型祠堂建筑群，是诸葛亮“躬耕南阳”的故址和刘备“三顾茅庐”故事的发生地。', '景区核心由武侯祠和全新打造的卧龙岗文化园组成。武侯祠始建于魏晋时期，历经修建，现存建筑多为明清风格，庄严肃穆。卧龙岗文化园于2022年开园，占地2000余亩，园内复建了诸葛草庐、躬耕陇亩等历史场景，并常态化上演《飞龙会》等实景演艺和灯光秀。', 60, 0, '08:30-18:00 (17:20停止售票，武侯祠博物馆17:30闭馆)', '020-89819991', '', '2030-02-11', '2026-05-16 20:28:38');
INSERT INTO `jingdianxinxi` VALUES (42, '2030-02-11 16:47:15', '南阳府衙博物馆', '人文景观、历史古迹 (全国重点文物保护单位，国家AAA级景区)', 'upload/jingdianxinxi_jingdiantupian2.jpg,upload/jingdianxinxi_jingdiantupian3.jpg,upload/jingdianxinxi_jingdiantupian4.jpg', '河南省南阳市宛城区民主街100号', '始建于公元1271年（元世祖至元八年），历经元、明、清、民国直至新中国，共历199任知府，是目前中国唯一保存完整、规制完备的封建社会府级官署衙门。', '建筑群坐北朝南，轴线对称，布局多路，院落数进。现存100余间房屋，保留了元、明、清三代的建筑艺术。衙门内基本保留了明清时期的格局和风貌，是研究中国古代官德文化和地方官制的重要实物资料。', 88, 2, '夏季：08:00-18:00\r\n冬季：08:00-17:00', '020-89819992', '', '2030-02-11', '2030-02-11 16:47:15');
INSERT INTO `jingdianxinxi` VALUES (43, '2030-02-11 16:47:15', '张仲景博物院（医圣祠）', '人文景观、纪念性建筑 (全国重点文物保护单位，国家AAA级景区)', 'upload/jingdianxinxi_jingdiantupian3.jpg,upload/jingdianxinxi_jingdiantupian4.jpg,upload/jingdianxinxi_jingdiantupian5.jpg', '河南省南阳市宛城区医圣祠街7号', '是我国东汉时期伟大的医学家、被尊称为“医圣”的张仲景的墓祠纪念地，集文物保护、中医药文献收藏、民众祭祀纪念于一体，也是“中国南阳张仲景医药文化节”的主体活动场所。', '祠宇建筑群坐北朝南，具有汉代艺术风格。馆内珍品丰富，镌刻有从伏羲、神农至清末的历代名医画像石刻114幅，是我国现有最多的历代名医画像石刻；还藏有古籍书刊万余册，其中白云阁本《伤寒杂病论》木刻版具有极高的学术价值。', 50, 3, '08:30-17:00', '020-89819993', '', '2030-02-11', '2030-02-11 16:47:15');
INSERT INTO `jingdianxinxi` VALUES (44, '2030-02-11 16:47:15', '南阳市汉画馆', '人文景观、博物馆 (国家一级博物馆)', 'upload/jingdianxinxi_jingdiantupian4.jpg,upload/jingdianxinxi_jingdiantupian5.jpg,upload/jingdianxinxi_jingdiantupian6.jpg', '河南省南阳市卧龙区汉画街398号', '是中国建馆最早、藏品最多、规模最大的一座汉代画像石刻艺术博物馆。它是一座收藏、保护、研究和陈列汉代画像石的专题性博物馆。', '馆藏汉画像石总量超过两千块，题材内容广泛，包括汉代的社会生活、神话传说、天文星象、舞乐百戏等，被誉为“一部绣像的汉代史”。其建筑风格古朴，与馆藏的汉代艺术珍品相得益彰。', 30, 4, '夏季：08:30-17:30\r\n冬季：08:30-17:00 (16:30停止入馆)', '020-89819994', '', '2030-02-11', '2026-05-16 17:30:52');
INSERT INTO `jingdianxinxi` VALUES (45, '2030-02-11 16:47:15', '西峡恐龙遗迹园', '自然景观、主题公园 (国家AAAAA级景区)', 'upload/jingdianxinxi_jingdiantupian5.jpg,upload/jingdianxinxi_jingdiantupian6.jpg,upload/jingdianxinxi_jingdiantupian7.jpg', '河南省南阳市西峡县丹水镇三里庙村', '以西峡县出土的、数量惊人的恐龙蛋化石群为核心资源，是一个集科普、观光、娱乐、休闲于一体的大型恐龙主题公园，被誉为“世界第九大奇迹”。', '园区主要由地质科普广场、恐龙蛋化石博物馆、恐龙蛋遗址馆和仿真恐龙园组成。游客可以置身于恐龙蛋遗址馆内，近距离观察原始埋藏状态的恐龙蛋化石，感受白垩纪时代的神奇与震撼。', 188, 5, '08:30-17:00', '020-89819995', '', '2030-02-11', '2030-02-11 16:47:15');
INSERT INTO `jingdianxinxi` VALUES (46, '2030-02-11 16:47:15', '内乡县衙', '人文景观、历史古迹 (全国重点文物保护单位，国家AAAA级景区)', 'upload/jingdianxinxi_jingdiantupian6.jpg,upload/jingdianxinxi_jingdiantupian7.jpg,upload/jingdianxinxi_jingdiantupian8.jpg', '河南省南阳市内乡县城东大街', '始建于元大德八年（公元1304年），历经元、明、清三代，是目前中国保存最完整的封建时代县级官署衙门，有“北有故宫，南有县衙”、“一座古县衙，半部官文化”的美誉。', '县衙建筑群严格按照清代官制衙署营建，布局严谨，肃穆壮观。其丰富多彩的楹联是一大特色，如“得一官不荣，失一官不辱，勿说一官无用，地方全靠一官；吃百姓之饭，穿百姓之衣，莫道百姓可欺，自己也是百姓”等，具有深刻的官德文化内涵。', 120, 6, '08:30-17:00', '020-89819996', '', '2030-02-11', '2030-02-11 16:47:15');
INSERT INTO `jingdianxinxi` VALUES (47, '2030-02-11 16:47:15', '南阳月季博览园', '自然景观、植物园', 'upload/jingdianxinxi_jingdiantupian7.jpg,upload/jingdianxinxi_jingdiantupian8.jpg,upload/jingdianxinxi_jingdiantupian9.jpg', '	河南省南阳市卧龙区孔明北路（南阳独山收费站南侧）', '被誉为“中国最美的月季园”，是展示南阳作为“中国月季之乡”独特魅力的窗口。这里汇集了来自世界各地的众多优良月季品种，花期长、花色丰富。', '园区是一个巨大的月季主题景观园林，每年4月至5月的月季盛花期，千余种月季竞相绽放，形成五彩斑斓的花海，是赏花、摄影和休闲的绝佳去处。园内还有古桩月季、树状月季等特色景观。', 130, 7, '08:30-17:00', '020-89819997', '', '2030-02-11', '2030-02-11 16:47:15');
INSERT INTO `jingdianxinxi` VALUES (48, '2030-02-11 16:47:15', '社旗山陕会馆', '人文景观、古建筑 (全国重点文物保护单位，国家AAAA级景区)', 'upload/jingdianxinxi_jingdiantupian8.jpg,upload/jingdianxinxi_jingdiantupian9.jpg,upload/jingdianxinxi_jingdiantupian10.jpg', '河南省南阳市社旗县赊店古镇永庆街', '由清代山西、陕西两省的商贾集资兴建，是当时他们“叙乡谊、通商情、敬关公”的场所。以其精美的建筑艺术和恢弘的气势闻名，被誉为“中国第一会馆”。', '会馆始建于清乾隆二十一年（1756年），历时136年才竣工。其建筑集宫殿、庙宇、商馆、民居、园林建筑之大成，装饰艺术极其繁复华丽，尤其是木雕、石雕、砖雕，工艺精湛，堪称一绝，是研究清代商业史和建筑艺术的珍贵实物。', 70, 8, '08:30-17:00', '020-89819998', '', '2030-02-11', '2026-05-16 17:22:58');

-- ----------------------------
-- Table structure for lvyouyouji
-- ----------------------------
DROP TABLE IF EXISTS `lvyouyouji`;
CREATE TABLE `lvyouyouji`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `youjimingcheng` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '游记名称',
  `youjifengmian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '游记封面',
  `chufadi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '出发地',
  `mudedi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '目的地',
  `chuxingshijian` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '出行时间',
  `chuxingtianshu` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '出行天数',
  `xingchengzhuti` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '行程主题',
  `tujingjingdian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '途径景点',
  `zhuyishixiang` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '注意事项',
  `youjineirong` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '游记内容',
  `faburiqi` date NULL DEFAULT NULL COMMENT '发布日期',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 39 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '旅游游记' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of lvyouyouji
-- ----------------------------
INSERT INTO `lvyouyouji` VALUES (31, '2030-02-11 16:47:15', '游记名称1', 'upload/lvyouyouji_youjifengmian1.jpg,upload/lvyouyouji_youjifengmian2.jpg,upload/lvyouyouji_youjifengmian3.jpg', '出发地1', '目的地1', '一月', '3天及以下', '行程主题1', '途径景点1', '注意事项1', '游记内容1', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (32, '2030-02-11 16:47:15', '游记名称2', 'upload/lvyouyouji_youjifengmian2.jpg,upload/lvyouyouji_youjifengmian3.jpg,upload/lvyouyouji_youjifengmian4.jpg', '出发地2', '目的地2', '一月', '3天及以下', '行程主题2', '途径景点2', '注意事项2', '游记内容2', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (33, '2030-02-11 16:47:15', '游记名称3', 'upload/lvyouyouji_youjifengmian3.jpg,upload/lvyouyouji_youjifengmian4.jpg,upload/lvyouyouji_youjifengmian5.jpg', '出发地3', '目的地3', '一月', '3天及以下', '行程主题3', '途径景点3', '注意事项3', '游记内容3', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (34, '2030-02-11 16:47:15', '游记名称4', 'upload/lvyouyouji_youjifengmian4.jpg,upload/lvyouyouji_youjifengmian5.jpg,upload/lvyouyouji_youjifengmian6.jpg', '出发地4', '目的地4', '一月', '3天及以下', '行程主题4', '途径景点4', '注意事项4', '游记内容4', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (35, '2030-02-11 16:47:15', '游记名称5', 'upload/lvyouyouji_youjifengmian5.jpg,upload/lvyouyouji_youjifengmian6.jpg,upload/lvyouyouji_youjifengmian7.jpg', '出发地5', '目的地5', '一月', '3天及以下', '行程主题5', '途径景点5', '注意事项5', '游记内容5', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (36, '2030-02-11 16:47:15', '游记名称6', 'upload/lvyouyouji_youjifengmian6.jpg,upload/lvyouyouji_youjifengmian7.jpg,upload/lvyouyouji_youjifengmian8.jpg', '出发地6', '目的地6', '一月', '3天及以下', '行程主题6', '途径景点6', '注意事项6', '游记内容6', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (37, '2030-02-11 16:47:15', '游记名称7', 'upload/lvyouyouji_youjifengmian7.jpg,upload/lvyouyouji_youjifengmian8.jpg,upload/lvyouyouji_youjifengmian9.jpg', '出发地7', '目的地7', '一月', '3天及以下', '行程主题7', '途径景点7', '注意事项7', '游记内容7', '2030-02-11');
INSERT INTO `lvyouyouji` VALUES (38, '2030-02-11 16:47:15', '游记名称8', 'upload/lvyouyouji_youjifengmian8.jpg,upload/lvyouyouji_youjifengmian9.jpg,upload/lvyouyouji_youjifengmian10.jpg', '出发地8', '目的地8', '一月', '3天及以下', '行程主题8', '途径景点8', '注意事项8', '游记内容8', '2030-02-11');

-- ----------------------------
-- Table structure for messages
-- ----------------------------
DROP TABLE IF EXISTS `messages`;
CREATE TABLE `messages`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `userid` bigint NOT NULL COMMENT '留言人id',
  `username` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '用户名',
  `avatarurl` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '留言内容',
  `cpicture` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '留言图片',
  `reply` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复内容',
  `rpicture` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '回复图片',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 139 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '意见反馈' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of messages
-- ----------------------------
INSERT INTO `messages` VALUES (131, '2030-02-11 16:47:16', 1, '用户名1', 'upload/messages_avatarurl1.jpg', '留言内容1', 'upload/messages_cpicture1.jpg', '回复内容1', 'upload/messages_rpicture1.jpg');
INSERT INTO `messages` VALUES (132, '2030-02-11 16:47:16', 2, '用户名2', 'upload/messages_avatarurl2.jpg', '留言内容2', 'upload/messages_cpicture2.jpg', '回复内容2', 'upload/messages_rpicture2.jpg');
INSERT INTO `messages` VALUES (133, '2030-02-11 16:47:16', 3, '用户名3', 'upload/messages_avatarurl3.jpg', '留言内容3', 'upload/messages_cpicture3.jpg', '回复内容3', 'upload/messages_rpicture3.jpg');
INSERT INTO `messages` VALUES (134, '2030-02-11 16:47:16', 4, '用户名4', 'upload/messages_avatarurl4.jpg', '留言内容4', 'upload/messages_cpicture4.jpg', '回复内容4', 'upload/messages_rpicture4.jpg');
INSERT INTO `messages` VALUES (135, '2030-02-11 16:47:16', 5, '用户名5', 'upload/messages_avatarurl5.jpg', '留言内容5', 'upload/messages_cpicture5.jpg', '回复内容5', 'upload/messages_rpicture5.jpg');
INSERT INTO `messages` VALUES (136, '2030-02-11 16:47:16', 6, '用户名6', 'upload/messages_avatarurl6.jpg', '留言内容6', 'upload/messages_cpicture6.jpg', '回复内容6', 'upload/messages_rpicture6.jpg');
INSERT INTO `messages` VALUES (137, '2030-02-11 16:47:16', 7, '用户名7', 'upload/messages_avatarurl7.jpg', '留言内容7', 'upload/messages_cpicture7.jpg', '回复内容7', 'upload/messages_rpicture7.jpg');
INSERT INTO `messages` VALUES (138, '2030-02-11 16:47:16', 8, '用户名8', 'upload/messages_avatarurl8.jpg', '留言内容8', 'upload/messages_cpicture8.jpg', '回复内容8', 'upload/messages_rpicture8.jpg');

-- ----------------------------
-- Table structure for news
-- ----------------------------
DROP TABLE IF EXISTS `news`;
CREATE TABLE `news`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '标题',
  `introduction` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '简介',
  `picture` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '图片',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '内容',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 109 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '公告信息' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of news
-- ----------------------------
INSERT INTO `news` VALUES (101, '2030-02-11 16:47:16', '有梦想，就要努力去实现', '不管你想要怎样的生活，你都要去努力争取，不多尝试一些事情怎么知道自己适合什么、不适合什么呢?你说你喜欢读书，让我给你列书单，你还问我哪里有那么多时间看书;你说自己梦想的职业是广告文案，问我如何成为一个文案，应该具备哪些素质;你说你计划晨跑，但总是因为学习、工作辛苦或者身体不舒服第二天起不了床;你说你一直梦想一个人去长途旅行，但是没钱，父母觉得危险。', 'upload/news_picture1.jpg', '<p>不管你想要怎样的生活，你都要去努力争取，不多尝试一些事情怎么知道自己适合什么、不适合什么呢?</p><p>你说你喜欢读书，让我给你列书单，你还问我哪里有那么多时间看书;你说自己梦想的职业是广告文案，问我如何成为一个文案，应该具备哪些素质;你说你计划晨跑，但总是因为学习、工作辛苦或者身体不舒服第二天起不了床;你说你一直梦想一个人去长途旅行，但是没钱，父母觉得危险。其实，我已经厌倦了你这样说说而已的把戏，我觉得就算我告诉你如何去做，你也不会照做，因为你根本什么都不做。</p><p>真正有行动力的人不需要别人告诉他如何做，因为他已经在做了。就算碰到问题，他也会自己想办法，自己动手去解决或者主动寻求可以帮助他的人，而不是等着别人为自己解决问题。</p><p>首先要学习独立思考。花一点时间想一下自己喜欢什么，梦想是什么，不要别人说想环游世界，你就说你的梦想是环游世界。</p><p>很多人说现实束缚了自己，其实在这个世界上，我们一直都可以有很多选择，生活的决定权也—直都在自己手上，只是我们缺乏行动力而已。</p><p>如果你觉得安于现状是你想要的，那选择安于现状就会让你幸福和满足;如果你不甘平庸，选择一条改变、进取和奋斗的道路，在这个追求的过程中，你也一样会感到快乐。所谓的成功，即是按照自己想要的生活方式生活。最糟糕的状态，莫过于当你想要选择一条不甘平庸、改变、进取和奋斗的道路时，却以一种安于现状的方式生活，最后抱怨自己没有得到想要的人生。</p><p>因为喜欢，你不是在苦苦坚持，也因为喜欢，你愿意投入时间、精力，长久以往，获得成功就是自然而然的事情。</p>');
INSERT INTO `news` VALUES (102, '2030-02-11 16:47:16', '又是一年毕业季', '又是一年毕业季，感慨万千，还记的自己刚进学校那时候的情景，我拖着沉重的行李箱站在偌大的教学楼前面，感叹自己未来的日子即将在这个陌生的校园里度过，而如今斗转星移，浮光掠影，弹指之间，那些青葱岁月如同白驹过隙般悄然从指缝溜走。过去的种种在胸口交集纠结，像打翻的五味瓶，甜蜜，酸楚，苦涩，一并涌上心头。', 'upload/news_picture2.jpg', '<p>又是一年毕业季，感慨万千，还记的自己刚进学校那时候的情景，我拖着沉重的行李箱站在偌大的教学楼前面，感叹自己未来的日子即将在这个陌生的校园里度过，而如今斗转星移，浮光掠影，弹指之间，那些青葱岁月如同白驹过隙般悄然从指缝溜走。</p><p>过去的种种在胸口交集纠结，像打翻的五味瓶，甜蜜，酸楚，苦涩，一并涌上心头。一直都是晚会的忠实参与者，无论是台前还是幕后，忽然间，角色转变，那种感觉确实难以用语言表达。</p><p>	过去的三年，总是默默地期盼着这个好雨时节，因为这时候，会有灿烂的阳光，会有满目的百花争艳，会有香甜的冰激凌，这是个毕业的季节，当时不经世事的我们会殷切地期待学校那一大堆的活动，期待穿上绚丽的演出服或者礼仪服，站在大礼堂镁光灯下尽情挥洒我们的澎拜的激情。</p><p>百感交集，隔岸观火与身临其境的感觉竟是如此不同。从来没想过一场晚会送走的是我们自己的时候会是怎样的感情，毕业就真的意味着结束吗?倔强的我们不愿意承认，谢谢学弟学妹们慷慨的将这次的主题定为“我们在这里”。我知道，这可能是他们对我们这些过来人的尊敬和施舍。</p><p>没有为这场晚会排练、奔波，没有为班级、学生会、文学院出点力，还真有点不习惯，百般无奈中，用“工作忙”个万能的借口来搪塞自己，欺骗别人。其实自己心里明白，那只是在逃避，只是不愿面对繁华落幕后的萧条和落寞。大四了，大家各奔东西，想凑齐班上的人真的是难上加难，敏燕从越南回来，刚落地就匆匆回了学校，那么恋家的人也启程回来了，睿睿学姐也是从家赶来跟我们团圆。大家—如既往的寒暄、打趣、调侃对方，似乎一切又回到了当初的单纯美好。</p><p>看着舞台上活泼可爱的学弟学妹们，如同一群机灵的小精灵，清澈的眼神，稚嫩的肢体，轻快地步伐，用他们那热情洋溢的舞姿渲染着在场的每一个人，我知道，我不应该羡慕嫉妒他们，不应该顾自怜惜逝去的青春，不应该感叹夕阳无限好，曾经，我们也拥有过，曾经，我们也年轻过，曾经，我们也灿烂过。我深深地告诉自己，人生的每个阶段都是美的，年轻有年轻的活力，成熟也有成熟的魅力。多—份稳重、淡然、优雅，也是漫漫时光掠影遗留下的.珍贵赏赐。</p>');
INSERT INTO `news` VALUES (103, '2030-02-11 16:47:16', '挫折路上，坚持常在心间', '回头看看，你会不会发现，曾经的你在这里摔倒过;回头看看，你是否发现，一次次地重复着，却从没爬起过。而如今，让我们把视线转向前方，那一道道金色的弧线，是流星飞逝的痕迹，或是成功运行的轨道。今天的你，是否要扬帆起航，让幸福来敲门?清晨的太阳撒向大地，神奇的宇宙赋予它神奇的色彩，大自然沐浴着春光，世界因太阳的照射而精彩，林中百鸟啾啾，河水轻轻流淌，汇成清宁的山间小调。', 'upload/news_picture3.jpg', '<p>回头看看，你会不会发现，曾经的你在这里摔倒过;回头看看，你是否发现，一次次地重复着，却从没爬起过。而如今，让我们把视线转向前方，那一道道金色的弧线，是流星飞逝的痕迹，或是成功运行的轨道。今天的你，是否要扬帆起航，让幸福来敲门?</p><p>清晨的太阳撒向大地，神奇的宇宙赋予它神奇的色彩，大自然沐浴着春光，世界因太阳的照射而精彩，林中百鸟啾啾，河水轻轻流淌，汇成清宁的山间小调。</p><p>是的，面对道途上那无情的嘲讽，面对步伐中那重复的摔跤，面对激流与硬石之间猛烈的碰撞，我们必须选择那富于阴雨，却最终见到彩虹的荆棘路。也许，经历了那暴风雨的洗礼，我们便会变得自信，幸福也随之而来。</p><p>司马迁屡遭羞辱，却依然在狱中撰写《史记》，作为一名史学家，不因王权而极度赞赏，也不因卑微而极度批判，然而他在坚持自己操守的同时，却依然要受统治阶级的阻碍，他似乎无权选择自己的本职。但是，他不顾于此，只是在面对道途的阻隔之时，他依然选择了走下去的信念。终于一部开山巨作《史记》诞生，为后人留下一份馈赠，也许在他完成毕生的杰作之时，他微微地笑了，没有什么比梦想实现更快乐的了......</p><p>	或许正如“长风破浪会有时，直挂云帆济沧海”一般，欣欣然地走向看似深渊的崎岖路，而在一番耕耘之后，便会发现这里另有一番天地。也许这就是困难与快乐的交融。</p><p>也许在形形色色的社会中，我们常能看到一份坚持，一份自信，但这里却还有一类人。这类人在暴风雨来临之际，只会闪躲，从未懂得这也是一种历炼，这何尝不是一份快乐。在阴暗的角落里，总是独自在哭，带着伤愁，看不到一点希望。</p><p>我们不能堕落于此，而要像海燕那般，在苍茫的大海上，高傲地飞翔，任何事物都无法阻挡，任何事都是幸福快乐的。</p>');
INSERT INTO `news` VALUES (104, '2030-02-11 16:47:16', '挫折是另一个生命的开端', '当遇到挫折或失败，你是看见失败还是看见机会?挫折是我们每个人成长的必经之路，它不是你想有就有，想没有就没有的。有句名言说的好，如果你想一生摆脱苦难，你就得是神或者是死尸。这句话形象地说明了挫折是伴随着人生的，是谁都逃不掉的。', 'upload/news_picture4.jpg', '<p>当遇到挫折或失败，你是看见失败还是看见机会?</p><p>挫折是我们每个人成长的必经之路，它不是你想有就有，想没有就没有的。有句名言说的好，如果你想一生摆脱苦难，你就得是神或者是死尸。这句话形象地说明了挫折是伴随着人生的，是谁都逃不掉的。</p><p>人生在世，从古到今，不分天子平民，机遇虽有不同，但总不免有身陷困境或遭遇难题之处，这时候唯有通权达变，才能使人转危为安，甚至反败为胜。</p><p>大部分的人，一生当中，最痛苦的经验是失去所爱的人，其次是丢掉一份工作。其实，经得起考验的人，就算是被开除也不会惊慌，要学会面对。</p><p>	“塞翁失马，焉知非福。”人生的道路，并不是每一步都迈向成功，这就是追求的意义。我们还要认识到一点，挫折作为一种情绪状态和一种个人体验，各人的耐受性是大不相同的，有的人经历了一次次挫折，就能够坚忍不拔，百折不挠;有的人稍遇挫折便意志消沉，一蹶不振。所以，挫折感是一种主观感受，因为人的目的和需要不同，成功标准不同，所以同一种活动对于不同的人可能会造成不同的挫折感受。</p><p>凡事皆以平常心来看待，对于生命顺逆不要太执著。能够“破我执”是很高层的人生境界。</p><p>人事的艰难就是一种考验。就像—支剑要有磨刀来磨，剑才会利:一块璞玉要有粗石来磨，才会发出耀眼的光芒。我们能够做到的，只是如何减少、避免那些由于自身的原因所造成的挫折，而在遇到痛苦和挫折之后，则力求化解痛苦，争取幸福。我们要知道，痛苦和挫折是双重性的，它既是我们人生中难以完全避免的，也是我们在争取成功时，不可缺少的一种动力。因为我认为，推动我们奋斗的力量，不仅仅是对成功的渴望，还有为摆脱痛苦和挫折而进行的奋斗。</p>');
INSERT INTO `news` VALUES (105, '2030-02-11 16:47:16', '你要去相信，没有到不了的明天', '有梦想就去努力，因为在这一辈子里面，现在不去勇敢的努力，也许就再也没有机会了。你要去相信，一定要相信，没有到不了的明天。不要被命运打败，让自己变得更强大。不管你现在是一个人走在异乡的街道上始终没有找到一丝归属感，还是你在跟朋友们一起吃饭开心址笑着的时候闪过一丝落寞。', 'upload/news_picture5.jpg', '<p>有梦想就去努力，因为在这一辈子里面，现在不去勇敢的努力，也许就再也没有机会了。你要去相信，一定要相信，没有到不了的明天。不要被命运打败，让自己变得更强大。</p><p>不管你现在是一个人走在异乡的街道上始终没有找到一丝归属感，还是你在跟朋友们一起吃饭开心址笑着的时候闪过一丝落寞。</p><p>	不管你现在是在图书馆里背着怎么也看不进去的英语单词，还是你现在迷茫地看不清未来的方向不知道要往哪走。</p><p>不管你现在是在努力着去实现梦想却没能拉近与梦想的距离，还是你已经慢慢地找不到自己的梦想了。</p><p>你都要去相信，没有到不了的明天。</p><p>	有的时候你的梦想太大，别人说你的梦想根本不可能实现;有的时候你的梦想又太小，又有人说你胸无大志;有的时候你对死党说着将来要去环游世界的梦想，却换来他的不屑一顾，于是你再也不提自己的梦想;有的时候你突然说起将来要开个小店的愿望，却发现你讲述的那个人，并没有听到你在说什么。</p><p>不过又能怎么样呢，未来始终是自己的，梦想始终是自己的，没有人会来帮你实现它。</p><p>也许很多时候我们只是需要朋友的一句鼓励，一句安慰，却也得不到。但是相信我，世界上还有很多人，只是想要和你说说话。</p><p>因为我们都一样。一样的被人说成固执，一样的在追逐他们眼里根本不在意的东西。</p><p>所以，又有什么关系呢，别人始终不是你、不能懂你的心情，你又何必多去解释呢。这个世界会来阻止你，困难也会接踵而至，其实真正关键的只有自己，有没有那个倔强。</p><p>这个世界上没有不带伤的人，真正能治愈自己的，只有自己。</p>');
INSERT INTO `news` VALUES (106, '2030-02-11 16:47:16', '离开是一种痛苦，是一种勇气，但同样也是一个考验，是一个新的开端', '无穷无尽是离愁，天涯海角遍寻思。当离别在即之时，当面对着相濡以沫兄弟般的朋友时，当面对着经历了四年的磨合而形成的真挚友谊之时，我内心激动无语，说一声再见，道一声珍重都很难出口。回想自己四年大学的风风雨雨，回想我们曾经共同经历的岁月流年，我感谢大家的相扶相依，感谢朋友们的莫大支持与帮助。虽然舍不得，但离别的脚步却不因我们的挚情而停滞。', 'upload/news_picture6.jpg', '<p>无穷无尽是离愁，天涯海角遍寻思。当离别在即之时，当面对着相濡以沫兄弟般的朋友时，当面对着经历了四年的磨合而形成的真挚友谊之时，我内心激动无语，说一声再见，道一声珍重都很难出口。回想自己四年大学的风风雨雨，回想我们曾经共同经历的岁月流年，我感谢大家的相扶相依，感谢朋友们的莫大支持与帮助。虽然舍不得，但离别的脚步却不因我们的挚情而停滞。离别的确是一种痛苦，但同样也是我们走入社会，走向新环境、新领域的一个开端，希望大家在以后新的工作岗位上能够确定自己的新起点，坚持不懈，向着更新、更高的目标前进，因为人生最美好的东西永远都在最前方!</p><p>忆往昔峥嵘岁月，看今朝潮起潮落，望未来任重而道远。作为新时代的我们，就应在失败时，能拼搏奋起，去谱写人生的辉煌。在成功时，亦能居安思危，不沉湎于一时的荣耀、鲜花和掌声中，时时刻刻怀着一颗积极寻找自己新的奶酪的心，处变不惊、成败不渝，始终踏着自己坚实的步伐，从零开始，不断向前迈进，这样才能在这风起云涌、变幻莫测的社会大潮中成为真正的弄潮儿!</p>');
INSERT INTO `news` VALUES (107, '2030-02-11 16:47:16', 'Leave未必是一种痛苦', '无穷无尽是离愁，天涯海角遍寻思。当离别在即之时，当面对着相濡以沫兄弟般的朋友时，当面对着经历了四年的磨合而形成的真挚友谊之时，我内心激动无语，说一声再见，道一声珍重都很难出口。回想自己四年大学的风风雨雨，回想我们曾经共同经历的岁月流年，我感谢大家的相扶相依，感谢朋友们的莫大支持与帮助。虽然舍不得，但离别的脚步却不因我们的挚情而停滞。', 'upload/news_picture7.jpg', '<p>无穷无尽是离愁，天涯海角遍寻思。当离别在即之时，当面对着相濡以沫兄弟般的朋友时，当面对着经历了四年的磨合而形成的真挚友谊之时，我内心激动无语，说一声再见，道一声珍重都很难出口。回想自己四年大学的风风雨雨，回想我们曾经共同经历的岁月流年，我感谢大家的相扶相依，感谢朋友们的莫大支持与帮助。虽然舍不得，但离别的脚步却不因我们的挚情而停滞。离别的确是一种痛苦，但同样也是我们走入社会，走向新环境、新领域的一个开端，希望大家在以后新的工作岗位上能够确定自己的新起点，坚持不懈，向着更新、更高的目标前进，因为人生最美好的东西永远都在最前方!</p><p>忆往昔峥嵘岁月，看今朝潮起潮落，望未来任重而道远。作为新时代的我们，就应在失败时，能拼搏奋起，去谱写人生的辉煌。在成功时，亦能居安思危，不沉湎于一时的荣耀、鲜花和掌声中，时时刻刻怀着一颗积极寻找自己新的奶酪的心，处变不惊、成败不渝，始终踏着自己坚实的步伐，从零开始，不断向前迈进，这样才能在这风起云涌、变幻莫测的社会大潮中成为真正的弄潮儿!</p>');
INSERT INTO `news` VALUES (108, '2030-02-11 16:47:16', '坚持才会成功', '回头看看，你会不会发现，曾经的你在这里摔倒过;回头看看，你是否发现，一次次地重复着，却从没爬起过。而如今，让我们把视线转向前方，那一道道金色的弧线，是流星飞逝的痕迹，或是成功运行的轨道。今天的你，是否要扬帆起航，让幸福来敲门?清晨的太阳撒向大地，神奇的宇宙赋予它神奇的色彩，大自然沐浴着春光，世界因太阳的照射而精彩，林中百鸟啾啾，河水轻轻流淌，汇成清宁的山间小调。', 'upload/news_picture8.jpg', '<p>回头看看，你会不会发现，曾经的你在这里摔倒过;回头看看，你是否发现，一次次地重复着，却从没爬起过。而如今，让我们把视线转向前方，那一道道金色的弧线，是流星飞逝的痕迹，或是成功运行的轨道。今天的你，是否要扬帆起航，让幸福来敲门?</p><p>清晨的太阳撒向大地，神奇的宇宙赋予它神奇的色彩，大自然沐浴着春光，世界因太阳的照射而精彩，林中百鸟啾啾，河水轻轻流淌，汇成清宁的山间小调。</p><p>是的，面对道途上那无情的嘲讽，面对步伐中那重复的摔跤，面对激流与硬石之间猛烈的碰撞，我们必须选择那富于阴雨，却最终见到彩虹的荆棘路。也许，经历了那暴风雨的洗礼，我们便会变得自信，幸福也随之而来。</p><p>司马迁屡遭羞辱，却依然在狱中撰写《史记》，作为一名史学家，不因王权而极度赞赏，也不因卑微而极度批判，然而他在坚持自己操守的同时，却依然要受统治阶级的阻碍，他似乎无权选择自己的本职。但是，他不顾于此，只是在面对道途的阻隔之时，他依然选择了走下去的信念。终于一部开山巨作《史记》诞生，为后人留下一份馈赠，也许在他完成毕生的杰作之时，他微微地笑了，没有什么比梦想实现更快乐的了......</p><p>	或许正如“长风破浪会有时，直挂云帆济沧海”一般，欣欣然地走向看似深渊的崎岖路，而在一番耕耘之后，便会发现这里另有一番天地。也许这就是困难与快乐的交融。</p><p>也许在形形色色的社会中，我们常能看到一份坚持，一份自信，但这里却还有一类人。这类人在暴风雨来临之际，只会闪躲，从未懂得这也是一种历炼，这何尝不是一份快乐。在阴暗的角落里，总是独自在哭，带着伤愁，看不到一点希望。</p><p>我们不能堕落于此，而要像海燕那般，在苍茫的大海上，高傲地飞翔，任何事物都无法阻挡，任何事都是幸福快乐的。</p>');

-- ----------------------------
-- Table structure for storeup
-- ----------------------------
DROP TABLE IF EXISTS `storeup`;
CREATE TABLE `storeup`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `userid` bigint NOT NULL COMMENT '用户id',
  `refid` bigint NULL DEFAULT NULL COMMENT '商品id',
  `tablename` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '表名',
  `name` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '名称',
  `picture` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '图片',
  `type` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT '1' COMMENT '类型(1:收藏,21:赞,22:踩,31:竞拍参与,41:关注)',
  `inteltype` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '推荐类型',
  `remark` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '备注',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '收藏表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of storeup
-- ----------------------------

-- ----------------------------
-- Table structure for systemintro
-- ----------------------------
DROP TABLE IF EXISTS `systemintro`;
CREATE TABLE `systemintro`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `title` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '标题',
  `subtitle` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '副标题',
  `content` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '内容',
  `picture1` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '图片1',
  `picture2` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '图片2',
  `picture3` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '图片3',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '关于我们' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of systemintro
-- ----------------------------
INSERT INTO `systemintro` VALUES (1, '2030-02-11 16:47:16', '系统简介', 'SYSTEM INTRODUCTION', '当遇到挫折或失败，你是看见失败还是看见机会?挫折是我们每个人成长的必经之路，它不是你想有就有，想没有就没有的。有句名言说的好，如果你想一生摆脱苦难，你就得是神或者是死尸。这句话形象地说明了挫折是伴随着人生的，是谁都逃不掉的。人生在世，从古到今，不分天子平民，机遇虽有不同，但总不免有身陷困境或遭遇难题之处，这时候唯有通权达变，才能使人转危为安，甚至反败为胜。大部分的人，一生当中，最痛苦的经验是失去所爱的人，其次是丢掉一份工作。其实，经得起考验的人，就算是被开除也不会惊慌，要学会面对。', 'upload/systemintro_picture1.jpg', 'upload/systemintro_picture2.jpg', 'upload/systemintro_picture3.jpg');

-- ----------------------------
-- Table structure for token
-- ----------------------------
DROP TABLE IF EXISTS `token`;
CREATE TABLE `token`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `userid` bigint NOT NULL COMMENT '用户id',
  `username` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '用户名',
  `tablename` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '表名',
  `role` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '角色',
  `token` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '密码',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '新增时间',
  `expiratedtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '过期时间',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 3 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = 'token表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of token
-- ----------------------------
INSERT INTO `token` VALUES (1, 1, 'admin', 'users', '管理员', 'h3z8xk53c2lw55ghkx6ooltqr513pgy7', '2026-05-16 02:56:11', '2026-05-16 21:27:40');
INSERT INTO `token` VALUES (2, 11, '账号1', 'yonghu', '用户', 'tjmgy1nf1fogwq4cpkavlb4emwtxh3fp', '2026-05-16 02:59:40', '2026-05-16 21:28:23');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `username` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '用户名',
  `password` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '密码',
  `role` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT '管理员' COMMENT '角色',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '新增时间',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户表' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, 'admin', 'admin', '管理员', '2030-02-11 16:47:16');

-- ----------------------------
-- Table structure for yonghu
-- ----------------------------
DROP TABLE IF EXISTS `yonghu`;
CREATE TABLE `yonghu`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `zhanghao` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '账号',
  `mima` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '密码',
  `xingming` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '姓名',
  `xingbie` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '性别',
  `youxiang` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '邮箱',
  `shoujihaoma` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '手机号码',
  `touxiang` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '头像',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `zhanghao`(`zhanghao`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 19 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of yonghu
-- ----------------------------
INSERT INTO `yonghu` VALUES (11, '2030-02-11 16:47:15', '账号1', '123456', '姓名1', '男', '773890001@qq.com', '13823888881', 'upload/yonghu_touxiang1.jpg');
INSERT INTO `yonghu` VALUES (12, '2030-02-11 16:47:15', '账号2', '123456', '姓名2', '男', '773890002@qq.com', '13823888882', 'upload/yonghu_touxiang2.jpg');
INSERT INTO `yonghu` VALUES (13, '2030-02-11 16:47:15', '账号3', '123456', '姓名3', '男', '773890003@qq.com', '13823888883', 'upload/yonghu_touxiang3.jpg');
INSERT INTO `yonghu` VALUES (14, '2030-02-11 16:47:15', '账号4', '123456', '姓名4', '男', '773890004@qq.com', '13823888884', 'upload/yonghu_touxiang4.jpg');
INSERT INTO `yonghu` VALUES (15, '2030-02-11 16:47:15', '账号5', '123456', '姓名5', '男', '773890005@qq.com', '13823888885', 'upload/yonghu_touxiang5.jpg');
INSERT INTO `yonghu` VALUES (16, '2030-02-11 16:47:15', '账号6', '123456', '姓名6', '男', '773890006@qq.com', '13823888886', 'upload/yonghu_touxiang6.jpg');
INSERT INTO `yonghu` VALUES (17, '2030-02-11 16:47:15', '账号7', '123456', '姓名7', '男', '773890007@qq.com', '13823888887', 'upload/yonghu_touxiang7.jpg');
INSERT INTO `yonghu` VALUES (18, '2030-02-11 16:47:15', '账号8', '123456', '姓名8', '男', '773890008@qq.com', '13823888888', 'upload/yonghu_touxiang8.jpg');

-- ----------------------------
-- Table structure for yonghugonglve
-- ----------------------------
DROP TABLE IF EXISTS `yonghugonglve`;
CREATE TABLE `yonghugonglve`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gonglvemingcheng` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '攻略名称',
  `jingdianfengmian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '景点封面',
  `jingdiandizhi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '景点地址',
  `jiaotongfangshi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '交通方式',
  `feiyongyusuan` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '费用预算',
  `youwantianshu` int NULL DEFAULT NULL COMMENT '游玩天数',
  `fujinmeishi` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '附近美食',
  `fujinjiudian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '附近酒店',
  `gonglvexiangqing` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '攻略详情',
  `zhanghao` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '账号',
  `xingming` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '姓名',
  `faburiqi` date NULL DEFAULT NULL COMMENT '发布日期',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 79 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户攻略' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of yonghugonglve
-- ----------------------------
INSERT INTO `yonghugonglve` VALUES (71, '2030-02-11 16:47:15', '攻略名称1', 'upload/yonghugonglve_jingdianfengmian1.jpg,upload/yonghugonglve_jingdianfengmian2.jpg,upload/yonghugonglve_jingdianfengmian3.jpg', '景点地址1', '飞机', '费用预算1', 1, '附近美食1', '附近酒店1', '攻略详情1', '账号1', '姓名1', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (72, '2030-02-11 16:47:15', '攻略名称2', 'upload/yonghugonglve_jingdianfengmian2.jpg,upload/yonghugonglve_jingdianfengmian3.jpg,upload/yonghugonglve_jingdianfengmian4.jpg', '景点地址2', '飞机', '费用预算2', 2, '附近美食2', '附近酒店2', '攻略详情2', '账号2', '姓名2', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (73, '2030-02-11 16:47:15', '攻略名称3', 'upload/yonghugonglve_jingdianfengmian3.jpg,upload/yonghugonglve_jingdianfengmian4.jpg,upload/yonghugonglve_jingdianfengmian5.jpg', '景点地址3', '飞机', '费用预算3', 3, '附近美食3', '附近酒店3', '攻略详情3', '账号3', '姓名3', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (74, '2030-02-11 16:47:15', '攻略名称4', 'upload/yonghugonglve_jingdianfengmian4.jpg,upload/yonghugonglve_jingdianfengmian5.jpg,upload/yonghugonglve_jingdianfengmian6.jpg', '景点地址4', '飞机', '费用预算4', 4, '附近美食4', '附近酒店4', '攻略详情4', '账号4', '姓名4', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (75, '2030-02-11 16:47:15', '攻略名称5', 'upload/yonghugonglve_jingdianfengmian5.jpg,upload/yonghugonglve_jingdianfengmian6.jpg,upload/yonghugonglve_jingdianfengmian7.jpg', '景点地址5', '飞机', '费用预算5', 5, '附近美食5', '附近酒店5', '攻略详情5', '账号5', '姓名5', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (76, '2030-02-11 16:47:15', '攻略名称6', 'upload/yonghugonglve_jingdianfengmian6.jpg,upload/yonghugonglve_jingdianfengmian7.jpg,upload/yonghugonglve_jingdianfengmian8.jpg', '景点地址6', '飞机', '费用预算6', 6, '附近美食6', '附近酒店6', '攻略详情6', '账号6', '姓名6', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (77, '2030-02-11 16:47:15', '攻略名称7', 'upload/yonghugonglve_jingdianfengmian7.jpg,upload/yonghugonglve_jingdianfengmian8.jpg,upload/yonghugonglve_jingdianfengmian9.jpg', '景点地址7', '飞机', '费用预算7', 7, '附近美食7', '附近酒店7', '攻略详情7', '账号7', '姓名7', '2030-02-11');
INSERT INTO `yonghugonglve` VALUES (78, '2030-02-11 16:47:15', '攻略名称8', 'upload/yonghugonglve_jingdianfengmian8.jpg,upload/yonghugonglve_jingdianfengmian9.jpg,upload/yonghugonglve_jingdianfengmian10.jpg', '景点地址8', '飞机', '费用预算8', 8, '附近美食8', '附近酒店8', '攻略详情8', '账号8', '姓名8', '2030-02-11');

-- ----------------------------
-- Table structure for yonghuyouji
-- ----------------------------
DROP TABLE IF EXISTS `yonghuyouji`;
CREATE TABLE `yonghuyouji`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `youjimingcheng` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '游记名称',
  `youjifengmian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '游记封面',
  `chufadi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '出发地',
  `mudedi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '目的地',
  `chuxingshijian` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '出行时间',
  `chuxingtianshu` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '出行天数',
  `xingchengzhuti` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '行程主题',
  `tujingjingdian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '途径景点',
  `zhuyishixiang` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '注意事项',
  `youjineirong` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '游记内容',
  `faburiqi` date NULL DEFAULT NULL COMMENT '发布日期',
  `zhanghao` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '账号',
  `xingming` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '姓名',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 89 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '用户游记' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of yonghuyouji
-- ----------------------------
INSERT INTO `yonghuyouji` VALUES (81, '2030-02-11 16:47:15', '游记名称1', 'upload/yonghuyouji_youjifengmian1.jpg,upload/yonghuyouji_youjifengmian2.jpg,upload/yonghuyouji_youjifengmian3.jpg', '出发地1', '目的地1', '一月', '3天及以下', '行程主题1', '途径景点1', '注意事项1', '游记内容1', '2030-02-11', '账号1', '姓名1');
INSERT INTO `yonghuyouji` VALUES (82, '2030-02-11 16:47:15', '游记名称2', 'upload/yonghuyouji_youjifengmian2.jpg,upload/yonghuyouji_youjifengmian3.jpg,upload/yonghuyouji_youjifengmian4.jpg', '出发地2', '目的地2', '一月', '3天及以下', '行程主题2', '途径景点2', '注意事项2', '游记内容2', '2030-02-11', '账号2', '姓名2');
INSERT INTO `yonghuyouji` VALUES (83, '2030-02-11 16:47:15', '游记名称3', 'upload/yonghuyouji_youjifengmian3.jpg,upload/yonghuyouji_youjifengmian4.jpg,upload/yonghuyouji_youjifengmian5.jpg', '出发地3', '目的地3', '一月', '3天及以下', '行程主题3', '途径景点3', '注意事项3', '游记内容3', '2030-02-11', '账号3', '姓名3');
INSERT INTO `yonghuyouji` VALUES (84, '2030-02-11 16:47:15', '游记名称4', 'upload/yonghuyouji_youjifengmian4.jpg,upload/yonghuyouji_youjifengmian5.jpg,upload/yonghuyouji_youjifengmian6.jpg', '出发地4', '目的地4', '一月', '3天及以下', '行程主题4', '途径景点4', '注意事项4', '游记内容4', '2030-02-11', '账号4', '姓名4');
INSERT INTO `yonghuyouji` VALUES (85, '2030-02-11 16:47:15', '游记名称5', 'upload/yonghuyouji_youjifengmian5.jpg,upload/yonghuyouji_youjifengmian6.jpg,upload/yonghuyouji_youjifengmian7.jpg', '出发地5', '目的地5', '一月', '3天及以下', '行程主题5', '途径景点5', '注意事项5', '游记内容5', '2030-02-11', '账号5', '姓名5');
INSERT INTO `yonghuyouji` VALUES (86, '2030-02-11 16:47:15', '游记名称6', 'upload/yonghuyouji_youjifengmian6.jpg,upload/yonghuyouji_youjifengmian7.jpg,upload/yonghuyouji_youjifengmian8.jpg', '出发地6', '目的地6', '一月', '3天及以下', '行程主题6', '途径景点6', '注意事项6', '游记内容6', '2030-02-11', '账号6', '姓名6');
INSERT INTO `yonghuyouji` VALUES (87, '2030-02-11 16:47:15', '游记名称7', 'upload/yonghuyouji_youjifengmian7.jpg,upload/yonghuyouji_youjifengmian8.jpg,upload/yonghuyouji_youjifengmian9.jpg', '出发地7', '目的地7', '一月', '3天及以下', '行程主题7', '途径景点7', '注意事项7', '游记内容7', '2030-02-11', '账号7', '姓名7');
INSERT INTO `yonghuyouji` VALUES (88, '2030-02-11 16:47:15', '游记名称8', 'upload/yonghuyouji_youjifengmian8.jpg,upload/yonghuyouji_youjifengmian9.jpg,upload/yonghuyouji_youjifengmian10.jpg', '出发地8', '目的地8', '一月', '3天及以下', '行程主题8', '途径景点8', '注意事项8', '游记内容8', '2030-02-11', '账号8', '姓名8');

-- ----------------------------
-- Table structure for youwangonglve
-- ----------------------------
DROP TABLE IF EXISTS `youwangonglve`;
CREATE TABLE `youwangonglve`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT '主键',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT '创建时间',
  `gonglvemingcheng` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '攻略名称',
  `jingdianfengmian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '景点封面',
  `jingdiandizhi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '景点地址',
  `jiaotongfangshi` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT '交通方式',
  `feiyongyusuan` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT '费用预算',
  `youwantianshu` int NULL DEFAULT NULL COMMENT '游玩天数',
  `fujinmeishi` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '附近美食',
  `fujinjiudian` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '附近酒店',
  `gonglvexiangqing` longtext CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL COMMENT '攻略详情',
  `faburiqi` date NULL DEFAULT NULL COMMENT '发布日期',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 29 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = '游玩攻略' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of youwangonglve
-- ----------------------------
INSERT INTO `youwangonglve` VALUES (21, '2030-02-11 16:47:15', '攻略名称1', 'upload/youwangonglve_jingdianfengmian1.jpg,upload/youwangonglve_jingdianfengmian2.jpg,upload/youwangonglve_jingdianfengmian3.jpg', '景点地址1', '飞机', '费用预算1', 1, '附近美食1', '附近酒店1', '攻略详情1', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (22, '2030-02-11 16:47:15', '攻略名称2', 'upload/youwangonglve_jingdianfengmian2.jpg,upload/youwangonglve_jingdianfengmian3.jpg,upload/youwangonglve_jingdianfengmian4.jpg', '景点地址2', '飞机', '费用预算2', 2, '附近美食2', '附近酒店2', '攻略详情2', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (23, '2030-02-11 16:47:15', '攻略名称3', 'upload/youwangonglve_jingdianfengmian3.jpg,upload/youwangonglve_jingdianfengmian4.jpg,upload/youwangonglve_jingdianfengmian5.jpg', '景点地址3', '飞机', '费用预算3', 3, '附近美食3', '附近酒店3', '攻略详情3', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (24, '2030-02-11 16:47:15', '攻略名称4', 'upload/youwangonglve_jingdianfengmian4.jpg,upload/youwangonglve_jingdianfengmian5.jpg,upload/youwangonglve_jingdianfengmian6.jpg', '景点地址4', '飞机', '费用预算4', 4, '附近美食4', '附近酒店4', '攻略详情4', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (25, '2030-02-11 16:47:15', '攻略名称5', 'upload/youwangonglve_jingdianfengmian5.jpg,upload/youwangonglve_jingdianfengmian6.jpg,upload/youwangonglve_jingdianfengmian7.jpg', '景点地址5', '飞机', '费用预算5', 5, '附近美食5', '附近酒店5', '攻略详情5', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (26, '2030-02-11 16:47:15', '攻略名称6', 'upload/youwangonglve_jingdianfengmian6.jpg,upload/youwangonglve_jingdianfengmian7.jpg,upload/youwangonglve_jingdianfengmian8.jpg', '景点地址6', '飞机', '费用预算6', 6, '附近美食6', '附近酒店6', '攻略详情6', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (27, '2030-02-11 16:47:15', '攻略名称7', 'upload/youwangonglve_jingdianfengmian7.jpg,upload/youwangonglve_jingdianfengmian8.jpg,upload/youwangonglve_jingdianfengmian9.jpg', '景点地址7', '飞机', '费用预算7', 7, '附近美食7', '附近酒店7', '攻略详情7', '2030-02-11');
INSERT INTO `youwangonglve` VALUES (28, '2030-02-11 16:47:15', '攻略名称8', 'upload/youwangonglve_jingdianfengmian8.jpg,upload/youwangonglve_jingdianfengmian9.jpg,upload/youwangonglve_jingdianfengmian10.jpg', '景点地址8', '飞机', '费用预算8', 8, '附近美食8', '附近酒店8', '攻略详情8', '2030-02-11');

SET FOREIGN_KEY_CHECKS = 1;
