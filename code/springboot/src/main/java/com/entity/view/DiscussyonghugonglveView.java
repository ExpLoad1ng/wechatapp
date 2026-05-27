package com.entity.view;

import com.entity.DiscussyonghugonglveEntity;

import com.baomidou.mybatisplus.annotations.TableName;
import org.apache.commons.beanutils.BeanUtils;
import java.lang.reflect.InvocationTargetException;

import java.io.Serializable;
 

/**
 * 用户攻略评论表
 * 后端返回视图实体辅助类   
 * （通常后端关联的表或者自定义的字段需要返回使用）
 * @author 
 * @email 
 * @date 2030-02-11 16:46:56
 */
@TableName("discussyonghugonglve")
public class DiscussyonghugonglveView  extends DiscussyonghugonglveEntity implements Serializable {
	private static final long serialVersionUID = 1L;

	public DiscussyonghugonglveView(){
	}
 
 	public DiscussyonghugonglveView(DiscussyonghugonglveEntity discussyonghugonglveEntity){
 	try {
			BeanUtils.copyProperties(this, discussyonghugonglveEntity);
		} catch (IllegalAccessException | InvocationTargetException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
 		
	}
}
