package com.service;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.service.IService;
import com.utils.PageUtils;
import com.entity.YonghuyoujiEntity;
import java.util.List;
import java.util.Map;
import com.entity.vo.YonghuyoujiVO;
import org.apache.ibatis.annotations.Param;
import com.entity.view.YonghuyoujiView;


/**
 * 用户游记
 *
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface YonghuyoujiService extends IService<YonghuyoujiEntity> {

    PageUtils queryPage(Map<String, Object> params);
    
   	List<YonghuyoujiVO> selectListVO(Wrapper<YonghuyoujiEntity> wrapper);
   	
   	YonghuyoujiVO selectVO(@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);
   	
   	List<YonghuyoujiView> selectListView(Wrapper<YonghuyoujiEntity> wrapper);
   	
   	YonghuyoujiView selectView(@Param("ew") Wrapper<YonghuyoujiEntity> wrapper);
   	
   	PageUtils queryPage(Map<String, Object> params,Wrapper<YonghuyoujiEntity> wrapper);
   	

}

