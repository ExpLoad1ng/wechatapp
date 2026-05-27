package com.entity.view;

import com.entity.LvyouyoujiEntity;

import com.baomidou.mybatisplus.annotations.TableName;
import org.apache.commons.beanutils.BeanUtils;
import java.lang.reflect.InvocationTargetException;

import java.io.Serializable;
 

/**
 * 旅游游记
 * 后端返回视图实体辅助类   
 * （通常后端关联的表或者自定义的字段需要返回使用）
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
@TableName("lvyouyouji")
public class LvyouyoujiView  extends LvyouyoujiEntity implements Serializable {
	private static final long serialVersionUID = 1L;

	public LvyouyoujiView(){
	}
 
 	public LvyouyoujiView(LvyouyoujiEntity lvyouyoujiEntity){
 	try {
			BeanUtils.copyProperties(this, lvyouyoujiEntity);
		} catch (IllegalAccessException | InvocationTargetException e) {
			// TODO Auto-generated catch block
			e.printStackTrace();
		}
 		
	}
}
