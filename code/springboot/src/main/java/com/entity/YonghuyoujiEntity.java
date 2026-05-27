package com.entity;

import com.baomidou.mybatisplus.annotations.TableId;
import com.baomidou.mybatisplus.annotations.TableName;
import javax.validation.constraints.NotBlank;
import javax.validation.constraints.NotEmpty;
import javax.validation.constraints.NotNull;

import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import java.lang.reflect.InvocationTargetException;

import java.io.Serializable;
import java.util.Date;
import java.util.List;

import org.springframework.format.annotation.DateTimeFormat;
import com.fasterxml.jackson.annotation.JsonFormat;
import org.apache.commons.beanutils.BeanUtils;
import com.baomidou.mybatisplus.annotations.TableField;
import com.baomidou.mybatisplus.enums.FieldFill;
import com.baomidou.mybatisplus.enums.IdType;


/**
 * 用户游记
 * 数据库通用操作实体类（普通增删改查）
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
@TableName("yonghuyouji")
public class YonghuyoujiEntity<T> implements Serializable {
	private static final long serialVersionUID = 1L;


	public YonghuyoujiEntity() {
		
	}
	
	public YonghuyoujiEntity(T t) {
		try {
			BeanUtils.copyProperties(this, t);
		} catch (IllegalAccessException | InvocationTargetException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
	}
	
	/**
	 * 主键id
	 */
	@TableId
	private Long id;
	/**
	 * 游记名称
	 */
					
	private String youjimingcheng;
	
	/**
	 * 游记封面
	 */
					
	private String youjifengmian;
	
	/**
	 * 出发地
	 */
					
	private String chufadi;
	
	/**
	 * 目的地
	 */
					
	private String mudedi;
	
	/**
	 * 出行时间
	 */
					
	private String chuxingshijian;
	
	/**
	 * 出行天数
	 */
					
	private String chuxingtianshu;
	
	/**
	 * 行程主题
	 */
					
	private String xingchengzhuti;
	
	/**
	 * 途径景点
	 */
					
	private String tujingjingdian;
	
	/**
	 * 注意事项
	 */
					
	private String zhuyishixiang;
	
	/**
	 * 游记内容
	 */
					
	private String youjineirong;
	
	/**
	 * 发布日期
	 */
				
	@JsonFormat(locale="zh", timezone="GMT+8", pattern="yyyy-MM-dd")
	@DateTimeFormat 		
	private Date faburiqi;
	
	/**
	 * 账号
	 */
					
	private String zhanghao;
	
	/**
	 * 姓名
	 */
					
	private String xingming;
	
	
	@JsonFormat(locale="zh", timezone="GMT+8", pattern="yyyy-MM-dd HH:mm:ss")
	@DateTimeFormat
	private Date addtime;

	public Date getAddtime() {
		return addtime;
	}
	public void setAddtime(Date addtime) {
		this.addtime = addtime;
	}

	public Long getId() {
		return id;
	}

	public void setId(Long id) {
		this.id = id;
	}
	/**
	 * 设置：游记名称
	 */
	public void setYoujimingcheng(String youjimingcheng) {
		this.youjimingcheng = youjimingcheng;
	}
	/**
	 * 获取：游记名称
	 */
	public String getYoujimingcheng() {
		return youjimingcheng;
	}
	/**
	 * 设置：游记封面
	 */
	public void setYoujifengmian(String youjifengmian) {
		this.youjifengmian = youjifengmian;
	}
	/**
	 * 获取：游记封面
	 */
	public String getYoujifengmian() {
		return youjifengmian;
	}
	/**
	 * 设置：出发地
	 */
	public void setChufadi(String chufadi) {
		this.chufadi = chufadi;
	}
	/**
	 * 获取：出发地
	 */
	public String getChufadi() {
		return chufadi;
	}
	/**
	 * 设置：目的地
	 */
	public void setMudedi(String mudedi) {
		this.mudedi = mudedi;
	}
	/**
	 * 获取：目的地
	 */
	public String getMudedi() {
		return mudedi;
	}
	/**
	 * 设置：出行时间
	 */
	public void setChuxingshijian(String chuxingshijian) {
		this.chuxingshijian = chuxingshijian;
	}
	/**
	 * 获取：出行时间
	 */
	public String getChuxingshijian() {
		return chuxingshijian;
	}
	/**
	 * 设置：出行天数
	 */
	public void setChuxingtianshu(String chuxingtianshu) {
		this.chuxingtianshu = chuxingtianshu;
	}
	/**
	 * 获取：出行天数
	 */
	public String getChuxingtianshu() {
		return chuxingtianshu;
	}
	/**
	 * 设置：行程主题
	 */
	public void setXingchengzhuti(String xingchengzhuti) {
		this.xingchengzhuti = xingchengzhuti;
	}
	/**
	 * 获取：行程主题
	 */
	public String getXingchengzhuti() {
		return xingchengzhuti;
	}
	/**
	 * 设置：途径景点
	 */
	public void setTujingjingdian(String tujingjingdian) {
		this.tujingjingdian = tujingjingdian;
	}
	/**
	 * 获取：途径景点
	 */
	public String getTujingjingdian() {
		return tujingjingdian;
	}
	/**
	 * 设置：注意事项
	 */
	public void setZhuyishixiang(String zhuyishixiang) {
		this.zhuyishixiang = zhuyishixiang;
	}
	/**
	 * 获取：注意事项
	 */
	public String getZhuyishixiang() {
		return zhuyishixiang;
	}
	/**
	 * 设置：游记内容
	 */
	public void setYoujineirong(String youjineirong) {
		this.youjineirong = youjineirong;
	}
	/**
	 * 获取：游记内容
	 */
	public String getYoujineirong() {
		return youjineirong;
	}
	/**
	 * 设置：发布日期
	 */
	public void setFaburiqi(Date faburiqi) {
		this.faburiqi = faburiqi;
	}
	/**
	 * 获取：发布日期
	 */
	public Date getFaburiqi() {
		return faburiqi;
	}
	/**
	 * 设置：账号
	 */
	public void setZhanghao(String zhanghao) {
		this.zhanghao = zhanghao;
	}
	/**
	 * 获取：账号
	 */
	public String getZhanghao() {
		return zhanghao;
	}
	/**
	 * 设置：姓名
	 */
	public void setXingming(String xingming) {
		this.xingming = xingming;
	}
	/**
	 * 获取：姓名
	 */
	public String getXingming() {
		return xingming;
	}

}
