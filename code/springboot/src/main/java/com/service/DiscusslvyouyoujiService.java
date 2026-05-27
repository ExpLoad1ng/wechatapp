package com.service;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.service.IService;
import com.utils.PageUtils;
import com.entity.DiscusslvyouyoujiEntity;
import java.util.List;
import java.util.Map;
import com.entity.vo.DiscusslvyouyoujiVO;
import org.apache.ibatis.annotations.Param;
import com.entity.view.DiscusslvyouyoujiView;


/**
 * 旅游游记评论表
 *
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface DiscusslvyouyoujiService extends IService<DiscusslvyouyoujiEntity> {

    PageUtils queryPage(Map<String, Object> params);
    
   	List<DiscusslvyouyoujiVO> selectListVO(Wrapper<DiscusslvyouyoujiEntity> wrapper);
   	
   	DiscusslvyouyoujiVO selectVO(@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);
   	
   	List<DiscusslvyouyoujiView> selectListView(Wrapper<DiscusslvyouyoujiEntity> wrapper);
   	
   	DiscusslvyouyoujiView selectView(@Param("ew") Wrapper<DiscusslvyouyoujiEntity> wrapper);
   	
   	PageUtils queryPage(Map<String, Object> params,Wrapper<DiscusslvyouyoujiEntity> wrapper);
   	

}

